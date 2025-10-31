from typing import Dict, List, Optional
from flask import Flask, request, jsonify
import pathlib
import uuid
import json


app = Flask(__name__)
thisdir = pathlib.Path(__file__).parent.absolute() # path to directory of this file

# Function to load and save the mail to/from the json file

def load_mail() -> List[Dict[str, str]]:
    """
    Loads the mail from the json file

    Returns:
        list: A list of dictionaries representing the mail entries
    """
    try:
        return json.loads(thisdir.joinpath('mail_db.json').read_text())
    except FileNotFoundError:
        return []

def save_mail(mail: List[Dict[str, str]]) -> None:
    """
    Saves the mail list to a json file

    Args:
        mail (list): A list of dictionaries representing the mail entries

    Returns:
        None
    """
    thisdir.joinpath('mail_db.json').write_text(json.dumps(mail, indent=4))

def add_mail(mail_entry: Dict[str, str]) -> str:
    """
    Adds a mail entry to the dictionary, then saves it to the json file

    Args:
        mail_entry (dict): A dictionary representing the mail entry that will be added to existing mail
    
    Returns:
        str: A string representing the generated id for the mail entry just added 
    """
    mail = load_mail()
    mail.append(mail_entry)
    mail_entry['id'] = str(uuid.uuid4()) # generate a unique id for the mail entry
    save_mail(mail)
    return mail_entry['id']

def delete_mail(mail_id: str) -> bool:
    """
    Deletes a mail entry, then saves the updated mail to the json file

    Args:
        mail_id (str): A string representing the id for the mail entry to be deleted

    Returns:
        bool: A boolean representing whether the mail ID exists and the corresponding entry was deleted
    """
    mail = load_mail()
    for i, entry in enumerate(mail):
        if entry['id'] == mail_id:
            mail.pop(i)
            save_mail(mail)
            return True

    return False

def get_mail(mail_id: str) -> Optional[Dict[str, str]]:
    """
    Returns a mail entry from all the mail

    Args:
        mail_id (str): A string representing the id for the mail entry to get
    
    Returns:
        dict or None: A dictionary representing the the mail entry, but returns None if it does not exist
    """
    mail = load_mail()
    for entry in mail:
        if entry['id'] == mail_id:
            return entry

    return None

def get_inbox(recipient: str) -> List[Dict[str, str]]:
    """
    Gets the mail entries for a specific recipient

    Args:
        recipient (str): A string representing the recipient whose mail entries to get
    
    Returns:
        list: A list of dictionaries representing all of the recipient's mail entries
    """
    mail = load_mail()
    inbox = []
    for entry in mail:
        if entry['recipient'] == recipient:
            inbox.append(entry)

    return inbox

def get_sent(sender: str) -> List[Dict[str, str]]:
    """
    Get the mail entries for a specific sender

    Args:
        sender (str): A string representing the sender whose mail entries to get

    Returns:
        list: A list of dictionaries representing all of the sender's mail entries
    """
    mail = load_mail()
    sent = []
    for entry in mail:
        if entry['sender'] == sender:
            sent.append(entry)

    return sent

# API routes - these are the endpoints that the client can use to interact with the server
@app.route('/mail', methods=['POST'])
def add_mail_route():
    """
    Summary: Adds a new mail entry to the json file

    Returns:
        str: The id of the new mail entry
    """
    mail_entry = request.get_json()
    mail_id = add_mail(mail_entry)
    res = jsonify({'id': mail_id})
    res.status_code = 201 # Status code for "created"
    return res

@app.route('/mail/<mail_id>', methods=['DELETE'])
def delete_mail_route(mail_id: str):
    """
    Summary: Deletes a mail entry from the json file

    Args:
        mail_id (str): The id of the mail entry to delete

    Returns:
        bool: True if the mail was deleted, False otherwise
    """
    status = delete_mail(mail_id) #obtain the boolean status
    res = jsonify({'deletion status': status}) #json response indicating deletion successfulness
    res.status_code = 200 #Status code for "ok"
    return res
    

@app.route('/mail/<mail_id>', methods=['GET'])
def get_mail_route(mail_id: str):
    """
    Summary: Gets a mail entry from the json file

    Args:
        mail_id (str): The id of the mail entry to get

    Returns:
        dict: A dictionary representing the mail entry if it exists, None otherwise
    """
    res = jsonify(get_mail(mail_id))
    res.status_code = 200 # Status code for "ok"
    return res

@app.route('/mail/inbox/<recipient>', methods=['GET'])
def get_inbox_route(recipient: str):
    """
    Summary: Gets all mail entries for a recipient from the json file

    Args:
        recipient (str): The recipient of the mail

    Returns:
        list: A list of dictionaries representing the mail entries
    """
    res = jsonify(get_inbox(recipient))
    res.status_code = 200
    return res

@app.route('/mail/sent/<sender>', methods=['GET'])
def get_sent_route(sender: str):
    """
    Summary: Gets all mail entries for a sender from the json file
    
    Args:
        sender (str): The sender of the mail
    
    Returns:
        list: A list of dictionaries representing the mail entries
    """
    res = jsonify(get_sent(sender)) #json response for the mail entries for a specific sender
    res.status_code = 200
    return res

if __name__ == '__main__':
    app.run(port=5000, debug=True) #if running server on RPi add host='0.0.0.0'