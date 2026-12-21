import json
import boto3
import requests



with open(".env", "r") as file:
   data = json.load(file)

file.close()

#get AWS key from JSON array
key_id = data['aws_key_id']
secret_key = data['aws_secret_access_key']
ghostwriterIP = data['ghostwriterIP']
ghostwriterAPIEndpoint = "https://" + ghostwriterIP + "/v1/graphql"
ghostwriterAPIKey = data['ghostwriterAPIKey']

while True:
    message = input("inframgr> ")
    command = message.split(" ")[0]

    if command in ("s3", "buckets"):
        s3 = boto3.resource('s3')
        for bucket in s3.buckets.all():
            print(bucket.name)


    elif command in ("gw", "ghostwriter", "Ghostwriter", "GhostWriter", "GW"):
        try:
            subcommand = message.split(' ')[1]
        except:
            continue

        if subcommand in ("help", "h", "-h", "-H"):
            print("""
            these services are for managing Ghostwriter,
            you can do this:
            gw client create (alias: gw c c) - create a new GW client
            gw client select (alias: gw c s) - select new client as your default workspace
            gw report select (alias: gw r s) - select a new report as your default workspace
            gw report fuzzy <name> (alias: gw r f <name>) - search for a report based on fuzzy name matching
            """)


        if subcommand in ("client", "c", "C", "cli", "-C"):
            operation = """
            query MyQuery {
                client {
                    id
                    name
                }
            }
            """
            response = requests.post(ghostwriterAPIEndpoint, json={"query": operation},headers={"Authorization": "Bearer " + ghostwriterAPIKey})
            



            


        else:
            print("Invalid ghostwriter functon, use 'gw help' for a list of what you can do")
            continue




    elif message in ("exit", "quit", "q", "gtfo"):
        print("goodbye...")
        exit()




    else:
        continue


    


