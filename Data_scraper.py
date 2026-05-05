# Import Libraries
import bs4
from bs4 import BeautifulSoup
import requests
import pandas as pd
import numpy as np
import html5lib
import lxml
import time
import re
import json
print('Libraries Imported')

years = list(range(2018, 2027))

####Baseball reference scrapping####

url_start = "https://www.baseball-reference.com/leagues/majors/{}-specialpos_cf-fielding.shtml"

for year in years:
    url = url_start.format(year)
    df = pd.read_html(str(url))
    player_fielding_data = df[2]


    ####Clean Data####

    #Remove duplicate names
    player_fielding_data = player_fielding_data.drop_duplicates(subset=["Name"], keep="first")

    #Drop in=between header rows
    player_fielding_data = player_fielding_data[player_fielding_data['Name'] != 'Name']

    #Convert Player names to string
    player_fielding_data["Name"] = player_fielding_data["Name"].astype(str)
    
    #Save data to CSV file
    player_fielding_data.to_csv("Center_fielder_fielding_data_{}.csv".format(year))


url2 = "https://baseballsavant.mlb.com/leaderboard/fielding-run-value?gameType=Regular&seasonStart={}&seasonEnd={}&type=fielder&position=8&minInnings=q&minResults=1"

for year in years:
    url = url2.format(year, year)

    headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                  '(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36'
    }

    resp = requests.get(url, headers=headers)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, 'html.parser')

    # The leaderboard table is rendered by JavaScript, but the page contains the data in a script tag as a JavaScript constant: const data = [...];
    script_tag = soup.find('script', string=re.compile(r'const data\s*=\s*\['))
    match = re.search(r'const data\s*=\s*(\[.*?\]);', script_tag.string, re.S)

    json_text = match.group(1)
    data = json.loads(json_text)

    df = pd.DataFrame(data)

    #Save to CSV file
    output_file = 'fielding_run_value_{}.csv'.format(year)
    df.to_csv(output_file, index=False)

url3 = "https://baseballsavant.mlb.com/leaderboard/outs_above_average?type=Fielder&startYear={}&endYear={}&split=yes&team=&range=year&min=q&pos=8&roles=&viz=show"
for year in years:
    url = url3.format(year, year)

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                      '(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36'
    }

    resp = requests.get(url, headers=headers)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, 'html.parser')

    # The leaderboard table is rendered by JavaScript, but the page contains the data in a script tag as a JavaScript variable: var data = [...];
    script_tag = None
    for tag in soup.find_all('script'):
        if not tag.string:
            continue
        if re.search(r'\b(?:var|const)?\s*data\s*=\s*\[', tag.string):
            script_tag = tag
            break

    if script_tag is None or script_tag.string is None:
        raise RuntimeError('Could not locate the embedded JavaScript data on the page.')

    match = re.search(r'\b(?:var|const)?\s*data\s*=\s*(\[[\s\S]*?\]);', script_tag.string, re.S)
    if not match:
        raise RuntimeError('Unable to extract the data array from the script content.')

    json_text = match.group(1)
    data = json.loads(json_text)

    if not data:
        raise RuntimeError('The extracted data array is empty.')

    print('Extracted', len(data), 'records from the page.')
    df = pd.DataFrame(data)

    #Save to CSV
    output_file = 'outs_above_average_{}.csv'.format(year)
    df.to_csv(output_file, index=False)

####Load Jump Data####
#### Load Jump data
url4 = "https://baseballsavant.mlb.com/leaderboard/outfield_jump?year={}&min=q"

years = list(range(2018, 2027))

for year in years:
    try:
        print(f'Scraping year {year}...')
        url = url4.format(year)

        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                          '(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36'
        }
        resp = requests.get(url, headers=headers, timeout=30)
        resp.raise_for_status()
        print(f'  Response status: {resp.status_code}')
        
        soup = BeautifulSoup(resp.text, 'html.parser')
        script_tag = soup.find('script', string=re.compile(r'var data\s*=\s*\['))
        
        if script_tag is None:
            print(f'  Warning: No script tag found for year {year}')
            continue
            
        match = re.search(r'var data\s*=\s*(\[.*?\]);', script_tag.string, re.S)
        if match is None:
            print(f'  Warning: No data match found for year {year}')
            continue
            
        json_text = match.group(1)
        data = json.loads(json_text)
        print(f'  Found {len(data)} records')

        df = pd.DataFrame(data)
        output_file = 'outfield_jump_data_{}.csv'.format(year)
        df.to_csv(output_file, index=False)
        
        #for item in data:
            #item['Year'] = year
            #jump_data.append(item)
            
    except Exception as e:
        print(f'  Error scraping year {year}: {e}')
        continue

    #Save to CSV
    #jump_df = pd.DataFrame(jump_data)
    #output_file = 'outfield_jump_data_{}.csv'.format(year)
    #jump_df.to_csv(output_file, index=False)


####Combine Dataframes####

#Drop players w/fewer than 50 games played in center field
#player_fielding_data['G'] = player_fielding_data['G'].astype(int)
#player_fielding_data = player_fielding_data[player_fielding_data['G'] > 50]
#Set player names as index
#player_fielding_data = player_fielding_data.set_index("Name")
print("Code Done")