# IoT Secure Over-The-Air (OTA) Firmware Updater

A cryptographic mock demonstrating how edge IoT devices verify the authenticity and integrity of firmware updates using Elliptic Curve Digital Signature Algorithm (ECDSA).

## Project Context
During my tenure as a Software Engineer at Farasafe, securing the firmware update pipeline for distributed smart devices was paramount. Supply chain attacks frequently target OTA mechanisms to flash malicious code directly onto hardware.

This project mocks the "Root of Trust" verification process, ensuring that an IoT device will only flash firmware that has been cryptographically signed by the manufacturer's private key.

## Features
* **ECDSA Signatures:** Uses the highly efficient `SECP256R1` elliptic curve, ideal for resource-constrained IoT edge devices.
* **Zero-Trust OTA:** Rejects any firmware bundle where the binary payload has been altered in transit or signed by an unauthorized key.

## Usage
```bash
pip install cryptography
python3 src/ota_client.py
```
