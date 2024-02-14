from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.exceptions import InvalidSignature
import json
import base64

class OTAUpdaterMock:
    """
    Mocks an IoT Edge Device's Over-The-Air (OTA) firmware update module.
    Verifies the ECDSA signature of the firmware payload before flashing to memory.
    """
    
    def __init__(self, manufacturer_public_key_pem):
        # The edge device comes pre-flashed with the manufacturer's public root of trust
        self.pub_key = manufacturer_public_key_pem

    def verify_and_flash(self, update_package_json):
        try:
            package = json.loads(update_package_json)
            firmware_bin = package["firmware_base64"].encode('utf-8')
            signature = base64.b64decode(package["signature_b64"])
            
            # Verify the ECDSA SHA-256 signature
            self.pub_key.verify(
                signature,
                firmware_bin,
                ec.ECDSA(hashes.SHA256())
            )
            print("[+] Signature Verified: Firmware authenticity confirmed. Initiating flash sequence...")
            self._flash_memory(firmware_bin)
            return True
            
        except InvalidSignature:
            print("[-] Critical Error: Firmware signature verification failed. Potential supply chain attack or MITM.")
            return False
        except Exception as e:
            print(f"[-] Malformed OTA Package: {e}")
            return False

    def _flash_memory(self, firmware_bin):
        # Mocking the physical flashing process (e.g., writing to SPI Flash)
        pass

if __name__ == "__main__":
    print("--- Farasafe Secure IoT OTA Demonstrator ---")
    
    # 1. Cloud Backend: Generate signing keys (Only backend has private key)
    private_key = ec.generate_private_key(ec.SECP256R1())
    public_key = private_key.public_key()
    
    # 2. Cloud Backend: Prepare and sign new firmware
    new_firmware_binary = b"10101010_MOCK_FIRMWARE_V2.0_10101010"
    signature = private_key.sign(new_firmware_binary, ec.ECDSA(hashes.SHA256()))
    
    ota_payload = json.dumps({
        "version": "v2.0.1",
        "firmware_base64": base64.b64encode(new_firmware_binary).decode('utf-8'),
        "signature_b64": base64.b64encode(signature).decode('utf-8')
    })
    
    # 3. Edge Device: Receives payload and verifies against its burned-in public key
    updater = OTAUpdaterMock(public_key)
    updater.verify_and_flash(ota_payload)
