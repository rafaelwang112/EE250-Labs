#Bonus point using API
import requests
import json

api_key= 'live_UROjmXEcJ3Z13Sox5k4rsa0Yc0sLf5HHp9bIjuECt8AYn90MqUZkhzMt8K9ZrhOR'

def get_cat_image(breed):
    URL = 'https://api.thecatapi.com/v1/images/search?api_key=' + api_key + "&breed_ids="+breed
    response = requests.get(URL) #making request to fetch cat data
    
    if response.status_code == 200:
        print ("Status 200: OK")
        data = json.loads(response.text) #parse JSON data into dict
        if data==[]: #handle empty list being returned
            return None
        print(f"Open this in your browser: {data[0]['url']}")

    else:
        print(f"Error: {response.status_code}. Something went wrong.")
 
if __name__ == '__main__':
    print ("1. abys\n2. aege\n3. bali\n4. pers\n5. pixi") 
    breed = input("Input one of the IDs to get a cat image of that breed: ") #get user input
    get_cat_image(breed)