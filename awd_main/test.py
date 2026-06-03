from bs4 import BeatifulSoap
import requests

# url='https://webscraper.io//test-sites/tables' \

# response=requests.get(url)

# print(response.content)

# soap=BeatifulSoap(response.content,'html.parser')
# print(soap)
# headings1=soap.find_all('h1')
# print(headings1)
# headings2=soap.find_all('h2')
# images=soap.find_all('img')
# print(images[0]['src'])
# print(images[0]['alts'])

# table=soap.find_all('table')[1]

# print(table)

# rows=table.find_all('tr')[1:]

# last_names=[]
# for row in rows:
#     print(row.find_all('td')[2])
#     last_names.append(row.find_all('td')[2].get_text())

# print(last_names)

url='https://en.wikipedia.org/wiki/Python_(programming_language)'
response=requests.get(url)
soap=BeatifulSoap(response.content,'html.parser')
datatype_table=soap.find(class_wikipedia='wikitable')
print(datatype_table)

body=datatype_table.find('tbody')
rows=body.find_all('tr')[1:]
mutable_type=[]
immutable_types=[]
for row in rows:
    data=row.find_all('td')
    print(data)
    if data[1].get_text()=='mutable':
        mutable_type.append(data[0].get_text().strip())
    else:
        immutable_types.append(data[0].get_text().strip())

print(f'mutable types: {mutable_type}')

print(f'immutable types: {immutable_types}')



