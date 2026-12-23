
import oqs

ALGORITHM = "SLH_DSA_PURE_SHA2_128S"


def test_valid_signature():
    message = b"Sometimes I love Cryptography"

    with oqs.Signature(ALGORITHM) as alice:
        alice_public_key = alice.generate_keypair()
        alice_signature = alice.sign(message)

        with oqs.Signature(ALGORITHM) as bob:
            assert bob.verify(message, alice_signature, alice_public_key)


def test_modified_message():
    message = b"Original message"
    modified_message = b"Modified message"

    with oqs.Signature(ALGORITHM) as alice:
        alice_public_key = alice.generate_keypair()
        alice_signature = alice.sign(message)

        with oqs.Signature(ALGORITHM) as bob:
            assert not bob.verify(modified_message, alice_signature, alice_public_key)


def test_modified_signature():
    message = b"I hate Cryptography"

    with oqs.Signature(ALGORITHM) as alice:
        alice_public_key = alice.generate_keypair()
        alice_signature = bytearray(alice.sign(message))

        alice_signature[0] ^= 1

        with oqs.Signature(ALGORITHM) as bob:
            assert not bob.verify(message, bytes(alice_signature), alice_public_key)


def test_expected_sizes():
    message = b"Testing SLH-DSA"

    with oqs.Signature(ALGORITHM) as alice:
        alice_public_key = alice.generate_keypair()
        signature = alice.sign(message)

        assert len(alice_public_key) == 32
        assert len(signature) == 7856
