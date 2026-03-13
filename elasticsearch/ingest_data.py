import os
import json
from dotenv import load_dotenv

from elasticsearch import Elasticsearch, helpers

load_dotenv()

client = Elasticsearch(
    os.environ["ELASTICSEARCH_URL"],
    api_key=os.environ["ELASTICSEARCH_API_KEY"]
)

index_name = "datasets-hackathon-gov-schemes"

# #Creating of Mappings
# mappings = {
#     "properties": {
#       "scheme_id":       { "type": "keyword" },
#       "title":           { "type": "text" },
#       "ministry":        { "type": "keyword" },
#       "scheme_type":     { "type": "keyword" },
#       "life_stage":      { "type": "keyword" },
#       "urgency":         { "type": "keyword" },
#       "duration":        { "type": "keyword" },
#       "source_url":      { "type": "keyword" },
#       "assistance_type": { "type": "keyword" },
#       "application_channel": { "type": "keyword" },

#       "eligibility": {
#         "properties": {
#           "citizenship":               { "type": "keyword" },
#           "citizenship_note":          { "type": "text" },
#           "housing_type":              { "type": "keyword" },
#           "income_ceiling_household":  { "type": "keyword" },
#           "income_per_capita_ceiling": { "type": "keyword" },
#           "income_soft_threshold":     { "type": "boolean" },
#           "employment_status":         { "type": "keyword" },
#           "age_minimum":               { "type": "integer" },
#           "age_note":                  { "type": "text" },
#           "marital_status":            { "type": "keyword" },
#           "ownership_restriction":     { "type": "text" }
#         }
#       },

#       "who_is_this_for": { "type": "text" },
#       "how_to_apply":    { "type": "text" },

#       "content": {
#         "type": "semantic_text",
#         "inference_id": ".elser-2-elasticsearch"
#       }
#     }
# }

# mapping_response = client.indices.put_mapping(index=index_name, body=mappings)
# print(mapping_response)

#Prepare data
# file_name = "/Users/sybilng/workspace/elastic-agent-builder/resources/hdb_dataset.json"
file_name = "/Users/sybilng/workspace/elastic-agent-builder/resources/gov_schemes.json"
try:
    with open(file_name, 'r') as file:
        docs = []
        data = json.load(file)
        for doc in data:
            response = client.index(index=index_name, document=doc)
            print(response)
except:
    print("Error Ingesting data")