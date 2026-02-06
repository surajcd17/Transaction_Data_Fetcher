#api client (Blockstream)

import requests

#used to create delays during a function execution 
import time

#To make the output readable and clean
import json

from requests.exceptions import Timeout, HTTPError , RequestException

BASE_URL = "https://blockstream.info/api"

def fetch_tx_info(txid):
    #Fetching full transaction info 
    tx_url = f"{BASE_URL}/tx/{txid}"
    max_attempts = 2
    backoff_seconds = 1.0        
    # This is the standard backoff time ,which is sufficient for server to resolve errors .


    status_url = f"{BASE_URL}/tx/{txid}/status"
    # Will be used at later stage of project when i work on status and confirmation
    
    for attempt in range(1,max_attempts+1):
        try:
            print(f"Attempt {attempt}: Fetching {tx_url}...")
            response = requests.get(tx_url,timeout =10)
            # Raises a HTTPError if its status 500,501 etc. form 
            response.raise_for_status()
            
            # Reaches here if it's 2xx form i.e Success
            return response.json()

        except (Timeout,requests.exceptions.HTTPError) as e:
            # There are only 2 things to take care as part of Retrying timeout or server is overloaded 
            is_timeout = isinstance(e, Timeout)
            is_5xx = response is not None and 500 <= response.status_code <= 599

            if(is_timeout or is_5xx) and attempt < max_attempts:
                print(f"Temproary error(also called Transient error) ({e}). Retrying in {backoff_seconds}s .... ")
                time.sleep(backoff_seconds)
                continue
            else:
                # If its like 404 error or similar form , Or last attempt 
                print(f"Final failure on attempt {attempt}: {e}")
                raise
        
        except RequestException as e:
            # crucial errors like eg: invalid url that shouldn't exist
            print(f"Crucial error: {e}")
            raise


# #Example to check working of api 
# try : 
#     tx_data = fetch_tx_info("4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b")
#     pretty_data = json.dumps(tx_data ,indent=6) # indent =0 adds just the new line .

#     print("Data recieved: ",pretty_data)
# except Exception as final_err:
#     print(f"Script stopped: {final_err}")
