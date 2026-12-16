from pathlib import Path
import subprocess
import sys
import time

privacy_policy = input("Do you accept the privacy policy? type \"see\" for the privacy policy (yes or no): ")
try_again = input("Do you want to try again? (yes or no): ")

if privacy_policy == "see":
    print("this program is open source and is not responsible for any data that is sent to the AI model. The AI model may store and use the data for training purposes. By using this program, you agree to the privacy policy of the AI model.")
    privacy_policy = input("Do you accept the privacy policy? (yes or no): ")

if privacy_policy == "yes":
    print("Thank you for accepting the privacy policy.")
    result = subprocess.run([sys.executable, str(Path(__file__).with_name("Client.py"))])
    if result.returncode != 0:
        print(f"The client stopped with error code {result.returncode}.")
    input("Press Enter to close...")

if privacy_policy == "no":
    print("You must accept the privacy policy to use this application.")
    if try_again == "yes":
        print("Please restart the application and accept the privacy policy to continue.")

    elif try_again == "no":
        print("You have chosen not to accept the privacy policy. Exiting the application.")
        time.sleep(2)
        exit()