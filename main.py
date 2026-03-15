from mongohandler import get_mongo_client, get_collections
from entities import initialize_users, generate_key, xor_encrypt, xor_decrypt
from bson.binary import Binary

def send_message(users_collection, chats_collection, sender: str, receiver: str) -> None:
    """
    Prompts the user for a message and encryption key, encrypts it,
    and stores it in the chats collection.
    """
    message = input("Enter your message: ")
    password = input("Enter the encryption key: ")
    
    user_record = users_collection.find_one({'userID': sender})
    if not user_record:
        print(f"Error: Sender '{sender}' not found.")
        return

    try:
        key = generate_key(password, user_record)
        encrypted_message = xor_encrypt(message, key)
        
        # Store the encrypted message
        chats_collection.insert_one({
            'sender': sender,
            'receiver': receiver,
            'message': Binary(encrypted_message)
        })
        print("Message sent successfully!")
    except Exception as e:
        print(f"An error occurred while sending the message: {e}")

def read_messages(users_collection, chats_collection, user: str) -> None:
    """
    Prompts for decryption key and displays all messages for the specified user.
    """
    user_record = users_collection.find_one({'userID': user})
    if not user_record:
        print(f"Error: User '{user}' not found.")
        return

    password = input("Enter the decryption key: ")
    
    try:
        key = generate_key(password, user_record)
        messages = chats_collection.find({'receiver': user})
        
        found = False
        for msg in messages:
            found = True
            try:
                encrypted_message = msg['message']
                decrypted_message = xor_decrypt(encrypted_message, key)
                print(f"From {msg['sender']}: {decrypted_message}")
            except Exception:
                print(f"From {msg['sender']}: [Error: Failed to decrypt. Wrong key?]")
        
        if not found:
            print("No messages found for you.")
            
    except Exception as e:
        print(f"An error occurred while reading messages: {e}")

# Main function to interact with the user
def main() -> None:
    """
    Main entry point for the chat application.
    """
    try:
        with get_mongo_client() as client:
            users_collection, chats_collection = get_collections(client)
            
            # Ensure experimental users exist
            initialize_users(users_collection)
            
            user = input("Enter your userID (Alice/Bob): ").strip()
            if not user:
                print("User ID cannot be empty.")
                return

            action = input("Do you want to (s)end or (r)ead messages? (s/r): ").lower().strip()
            
            if action in ['s', 'send']:
                receiver = input("Enter the receiver's userID: ").strip()
                if not receiver:
                    print("Receiver ID cannot be empty.")
                    return
                send_message(users_collection, chats_collection, user, receiver)
            elif action in ['r', 'read']:
                read_messages(users_collection, chats_collection, user)
            else:
                print("Invalid action. Please enter 'send' or 'read'.")
    except Exception as e:
        print(f"Critical error: {e}")

if __name__ == "__main__":
    main()