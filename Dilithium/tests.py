
import oqs

ALGORITHM = "ML-DSA-65"

def test_valid_signature():
    message = b"Post-Quantum Cryptography Project"

    with oqs.Signature(ALGORITHM) as alice:
        public_key = alice.generate_keypair()
        signature = alice.sign(message)

        with oqs.Signature(ALGORITHM) as bob:
            assert bob.verify(message, signature, public_key)


def test_modified_message():
    message = b"Original message"
    modified_message = b"Modified message"

    with oqs.Signature(ALGORITHM) as alice:
        public_key = alice.generate_keypair()
        signature = alice.sign(message)

        with oqs.Signature(ALGORITHM) as bob:
            assert not bob.verify(
                modified_message,
                signature,
                public_key
            )


def test_modified_signature():
    message = b"Post-Quantum Cryptography Project"

    with oqs.Signature(ALGORITHM) as alice:
        public_key = alice.generate_keypair()
        signature = bytearray(alice.sign(message))

        # Modify one byte of the signature
        signature[0] ^= 1

        with oqs.Signature(ALGORITHM) as bob:
            assert not bob.verify(
                message,
                bytes(signature),
                public_key
            )


def test_expected_sizes():
    message = b"Testing ML-DSA-65"

    with oqs.Signature(ALGORITHM) as alice:
        public_key = alice.generate_keypair()
        signature = alice.sign(message)

        assert len(public_key) == 1952
        assert len(signature) == 3309