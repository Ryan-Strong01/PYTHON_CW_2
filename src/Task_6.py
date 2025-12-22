#Task 6 part A & B
#method 1 to read in file and return the list
#method 2 search for entry in the list
#method 3 should pickle it
#method 4 should unpickle it
#main should loop for entry
import pickle

def read_file():

    bank_records = ""
    try:
        bank_records = open("bank_entries.txt","r")
    except:
        print("ERROR: the file containing bank records can no longer be found")
        return

    validated_records = []

    for each_record in bank_records:
        each_record = each_record.strip("\n")
        if each_record[0] == "#":
            continue

        account_number, account_balance = each_record.split(",")
        account_number = account_number.strip()
        account_balance = account_balance.strip()

        account_details = [account_number,account_balance]
        validated_records.append(account_details)
    bank_records.close()
    return validated_records

def find_account(account_number):
    for each_account in accounts:
        if each_account[0] == account_number:
            return each_account[1]

    return "ERROR"

def pickle_accounts():

    if len(accounts) == 0:
        print("ERROR: no accounts to pickle")
        return

    pickle_file = open("pickle_dump.txt", "wb")
    pickle.dump(accounts, pickle_file)
    pickle_file.close()

def unpickle_accounts():
    pickle_file = open("pickle_dump.txt", "rb")
    unserialised_data = pickle.load(pickle_file)

    if len(unserialised_data) == 0:
        print("ERROR: no accounts found in pickle file")
        return

    pickle_file.close()
    return unserialised_data


accounts = read_file()
pickle_accounts()
accounts = unpickle_accounts()
def main():
    print(accounts)
    valid_entry_not_provided = True

    while valid_entry_not_provided:
        user_inputted_account_no = input("Please enter the account number: ")
        valid_balance_check = find_account(user_inputted_account_no)

        if "ERROR" in valid_balance_check:
            print("ERROR: The account number you have provided does not exist, please try again")
            continue

        print(f"The balance for account number {user_inputted_account_no} is: £{valid_balance_check}")
        valid_entry_not_provided = False

main()
