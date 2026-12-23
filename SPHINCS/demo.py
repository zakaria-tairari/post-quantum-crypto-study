
import oqs

ALGORITHM = "SLH_DSA_PURE_SHA2_128S"

def main():
    print("=== SLH-DSA-SHA2-128s (SPHINCS+) Digital Signature Demo ===\n")

    # --------------------------------------------------
    # STEP 1: Alice generates her key pair
    # --------------------------------------------------

    print("[1] Alice generates her key pair")

    with oqs.Signature(ALGORITHM) as alice:
        alice_public_key = alice.generate_keypair()

        print("Public key generated.")
        print("Public key size:", len(alice_public_key), "bytes")

        # The private key is held inside the alice object.
        # It is not shared with Bob.

        # --------------------------------------------------
        # STEP 2: Alice prepares a message
        # --------------------------------------------------

        print("\n[2] Alice prepares a message")

        message = b"I love Cryptography"

        print("Message:", message.decode("utf-8"))

        # --------------------------------------------------
        # STEP 3: Alice signs the message
        # --------------------------------------------------

        print("\n[3] Alice signs the message")

        signature = alice.sign(message)

        print("Digital signature generated.")
        print("Signature size:", len(signature), "bytes")

        # --------------------------------------------------
        # STEP 4: Alice sends the message and signature to Bob
        # --------------------------------------------------

        print("\n[4] Alice sends the message and signature to Bob")

        # In a real-world scenario, both the message and
        # signature would be sent over the network.
        # Alice's public key must also be available to Bob.

        # --------------------------------------------------
        # STEP 5: Bob verifies Alice's signature
        # --------------------------------------------------

        print("\n[5] Bob verifies Alice's signature")

        with oqs.Signature(ALGORITHM) as bob:
            is_valid = bob.verify(message, signature, alice_public_key)

            if is_valid:
                print("SUCCESS: Alice's signature is valid.")
            else:
                print("FAILURE: Alice's signature is invalid.")

            # --------------------------------------------------
            # STEP 6: Test message integrity
            # --------------------------------------------------

            print("\n[6] Bob checks whether the message was modified")

            modified_message = b"I hate Cryptography"
            print("Modified message:", modified_message.decode())

            tampered_result = bob.verify(modified_message, signature, alice_public_key)

            if not tampered_result:
                print("SUCCESS: Modified message rejected.")
            else:
                print("FAILURE: Modified message accepted.")

if __name__ == "__main__":
    main()
