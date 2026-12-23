import oqs

ALGORITHM = "ML-KEM-768"


def test_ml_kem_exchange():

    with oqs.KeyEncapsulation(ALGORITHM) as alice:

        alice_public_key = alice.generate_keypair()

        with oqs.KeyEncapsulation(ALGORITHM) as bob:

            ciphertext, bob_secret = bob.encap_secret(alice_public_key)
            alice_secret = alice.decap_secret(ciphertext)

            assert bob_secret == alice_secret


def test_expected_sizes():

    with oqs.KeyEncapsulation(ALGORITHM) as alice:

        alice_public_key = alice.generate_keypair()

        assert len(alice_public_key) == 1184

        with oqs.KeyEncapsulation(ALGORITHM) as bob:

            ciphertext, shared_secret = bob.encap_secret(alice_public_key)

            assert len(ciphertext) == 1088
            assert len(shared_secret) == 32