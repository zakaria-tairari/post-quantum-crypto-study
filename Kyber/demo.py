import oqs

ALGORITHM = "ML-KEM-768"

def main():
    print("=== ML-KEM-768 (Kyber) Key Encapsulation Demo ===\n")

    # --------------------------------------------------
    # STEP 1: Alice generates her key pair
    # --------------------------------------------------

    print("[1] Alice generates her key pair")

    with oqs.KeyEncapsulation(ALGORITHM) as alice:
        alice_public_key = alice.generate_keypair()

        print("Public key generated.")
        print("Public key size:", len(alice_public_key), "bytes")

        # The private key is held inside alice object. 
        # It is not shared with Bob.

        # --------------------------------------------------
        # STEP 2: Bob receives Alice's public key
        # --------------------------------------------------

        print("\n[2] Bob receives Alice's public key")

        with oqs.KeyEncapsulation(ALGORITHM) as bob:

            # --------------------------------------------------
            # STEP 3: Bob encapsulates a shared secret
            # --------------------------------------------------

            print("\n[3] Bob encapsulates a shared secret")

            ciphertext, bob_shared_secret = bob.encap_secret(alice_public_key)

            print("Ciphertext generated.")
            print("Ciphertext size:", len(ciphertext), "bytes")
            print("Bob's shared secret size:", len(bob_shared_secret), "bytes")

            # --------------------------------------------------
            # STEP 4: Bob sends the ciphertext to Alice
            # --------------------------------------------------

            # In a real-worl scenario, the ciphertext woud be sent over the network.

            print("\n[4] Bob sends the ciphertext to Alice")

            # --------------------------------------------------
            # STEP 5: Alice decapsulates the ciphertext
            # --------------------------------------------------

            print("\n[5] Alice decapsulates the ciphertext")

            alice_shared_secret = alice.decap_secret(ciphertext)

            print("Alice's shared secret size:", len(alice_shared_secret), "bytes")

            # --------------------------------------------------
            # STEP 6: Compare the two shared secrets
            # --------------------------------------------------

            print("\n[6] Verify the shared secrets")

            if bob_shared_secret == alice_shared_secret:
                print("SUCCESS: Both parties have the same secret.")
            else:
                print("FAILURE: The shared secrets do not match.")

if __name__ == "__main__":
    main()
