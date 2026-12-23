# Post-Quantum Cryptography Implementation and Benchmarking

A research study exploring Post-Quantum Cryptography (PQC) through the implementation, testing and performance evaluation of three NIST-standardized algorithms: ML-KEM, ML-DSA and SLH-DSA.

The project uses [liboqs](https://github.com/open-quantum-safe/liboqs) and its Python wrapper to demonstrate how post-quantum cryptographic algorithms work and compare their performance.

## Contributors

- **Zakaria TAIRARI** – [@zakaria-tairari](https://github.com/zakaria-tairari)
- **Youssef SARRAD** – [@uzzi540](https://github.com/uzzi540)

## 1. Project Overview

Quantum computers pose a potential threat to traditional public-key cryptographic systems such as RSA and ECC. Post-quantum cryptography aims to develop cryptographic algorithms that remain secure against both classical and quantum attacks.

This project focuses on three algorithms:

| Algorithm | Former Name | Purpose | NIST Standard |
|---|---|---|---|
| ML-KEM-768 | Kyber | Key encapsulation | FIPS 203 |
| ML-DSA-65 | Dilithium | Digital signatures | FIPS 204 |
| SLH-DSA-SHA2-128s | SPHINCS+ | Digital signatures | FIPS 205 |

## 2. Project Structure

```text
post-quantum-cryptography/
│
├── Kyber/
│   ├── demo.py
│   └── tests.py
│
├── Dilithium/
│   ├── demo.py
│   └── tests.py
│
├── SPHINCS/
│   ├── demo.py
│   └── tests.py
│
├── Benchmarks/
│   ├── post_quantum_benchmarks.ipynb
│   └── results/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 3. Technologies Used

- **Python** – Implementation and experimentation.
- **liboqs** – Open Quantum Safe cryptographic library.
- **liboqs-python** – Python bindings for liboqs.
- **Jupyter Notebook** – Benchmarking and performance analysis.
- **Pandas** – Results processing and DataFrame visualization.
- **Matplotlib** – Performance charts.
- **Pytest** – Automated testing.

## 4. Installation

### Prerequisites

- Python 3.10 or newer (use a version supported by your installed liboqs-python release)
- Git
- CMake and a C compiler
- liboqs installed and configured

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/post-quantum-crypto-study.git

cd post-quantum-crypto-study
```

### Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### Install Python dependencies

```bash
pip install -r requirements.txt
```

Make sure liboqs is installed and that `OQS_INSTALL_PATH` and the native library search path are configured correctly for your system.

## 5. Running the Demonstrations

Each algorithm has a demonstration script illustrating its main cryptographic operations.

### ML-KEM-768 (Kyber)

```bash
python Kyber/demo.py
```

Demonstrates:
- Key pair generation.
- Shared-secret encapsulation.
- Shared-secret decapsulation.
- Verification that both parties derive the same secret.

### ML-DSA-65 (Dilithium)

```bash
python Dilithium/demo.py
```

Demonstrates:
- Key pair generation.
- Message signing.
- Signature verification.
- Detection of modified messages.

### SLH-DSA-SHA2-128s (SPHINCS+)

```bash
python SPHINCS/demo.py
```

Demonstrates:
- Key pair generation.
- Message signing.
- Signature verification.
- Detection of modified messages.

## 6. Running the Tests

Each algorithm includes automated tests covering successful operations and tampering scenarios.

Run the tests individually:

```bash
pytest -v Kyber/tests.py
pytest -v Dilithium/tests.py
pytest -v SPHINCS/tests.py
```

Or run the complete test suite:

```bash
pytest -v
```

## 7. Benchmarking

The benchmarking notebook is located at:

```text
Benchmarks/post_quantum_benchmarks.ipynb
```

The notebook evaluates the performance of all three algorithms by measuring:

- Key generation time.
- Encapsulation and decapsulation time for ML-KEM.
- Signing and verification time for ML-DSA and SLH-DSA.
- Public-key, ciphertext and signature sizes.

## 8. Main Observations

The experiments highlight important differences between lattice-based and hash-based cryptography.

- **ML-DSA-65** demonstrates significantly faster signing and verification than SLH-DSA-SHA2-128s in our benchmark.
- **SLH-DSA-SHA2-128s** has a much smaller public key but produces larger signatures.
- **ML-KEM-768** demonstrates efficient key encapsulation and decapsulation.

These results illustrate the trade-offs between computational performance, storage requirements and cryptographic assumptions.

**Disclaimer:** This project is developed for educational and academic purposes. The implementations rely on liboqs and are intended to demonstrate and evaluate post-quantum cryptographic algorithms, not to provide a production-ready cryptographic application.

## 9. References

- [NIST FIPS 203 – Module-Lattice-Based Key-Encapsulation Mechanism Standard](https://csrc.nist.gov/pubs/fips/203/final)
- [NIST FIPS 204 – Module-Lattice-Based Digital Signature Standard](https://csrc.nist.gov/pubs/fips/204/final)
- [NIST FIPS 205 – Stateless Hash-Based Digital Signature Standard](https://csrc.nist.gov/pubs/fips/205/final)
- [Open Quantum Safe – liboqs](https://github.com/open-quantum-safe/liboqs)
- [Open Quantum Safe – liboqs-python](https://github.com/open-quantum-safe/liboqs-python)