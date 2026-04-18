import requests

def search(name):
    url = f"https://api.jikan.moe/v4/anime?q={name}"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if data["data"]:
            anime = data["data"][0]
            
            print("Result")
            print("> Title: ", anime["title"])
            print("> Episode: ",anime["episodes"])
            print("> Score: ",anime["score"])
            print("> Status: ",anime["status"])
            print("> Synopsis: ",anime["synopsis"])
            
        else:
            print("Not found!")
    
    except:
        print("Error!")
     
while True:
        name = input("Anime name: ")
        search(name)
        
        ulang = input("Search again? (y/n): ")
        if ulang.lower() != 'y':
            print("End!")
            break
        
        
        
    