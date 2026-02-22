import json 
from pydantic import BaseModel, computed_field
from typing import List, Dict

def json_to_dict(file_path):
    with open(file_path, "r") as file:
        dict_data = json.load(file)
    return dict_data


class DataValidation(BaseModel):
    Hotel_name : str 
    Location : str = None
    Facility : List[str] = None
    Total_rating : float = None
    subrating : Dict[str, str] = None
    Review : int = None


def extract_data(dict_data):
    air_bnb_data = {}
    air_bnb_data["Hotel_name"] = dict_data["niobeClientData"][0][1]["data"]["presentation"]["stayProductDetailPage"]["sections"]["sections"][2]["section"]["shareSave"]["embedData"]["name"]
    air_bnb_data["Location"] = dict_data["niobeClientData"][0][1]["data"]["presentation"]["stayProductDetailPage"]["sections"]["sections"][4]["section"]["localizedLocation"]
    
    feacher_list =  dict_data["niobeClientData"][0][1]["data"]["presentation"]["stayProductDetailPage"]["sections"]["sections"][4]["section"]["descriptionItems"]
    air_bnb_data["Facility"] =  []
    for data in feacher_list:
        air_bnb_data["Facility"].append(data["title"])

    air_bnb_data["Total_rating"] = dict_data["niobeClientData"][0][1]["data"]["presentation"]["stayProductDetailPage"]["sections"]["sections"][2]["section"]["shareSave"]["embedData"]["starRating"]
    air_bnb_data["subrating"] = {}
    rating_list = dict_data["niobeClientData"][0][1]["data"]["presentation"]["stayProductDetailPage"]["sections"]["sections"][6]["section"]["ratings"]
    for data in rating_list:
        label_name = data["label"] 
        air_bnb_data["subrating"][label_name] = data["localizedRating"]

    air_bnb_data["Review"] = dict_data["niobeClientData"][0][1]["data"]["presentation"]["stayProductDetailPage"]["sections"]["sections"][2]["section"]["shareSave"]["embedData"]["reviewCount"]
    air_bnb_data["Image_url"] = {}
    media_list = dict_data["niobeClientData"][0][1]["data"]["presentation"]["stayProductDetailPage"]["sections"]["sections"][2]["section"]["mediaItems"]
    for data in media_list:
        image_name = data["accessibilityLabel"].split(" image ")[0].replace(" ","_")
        exist_image_name = air_bnb_data.get("Image_url").get(image_name)
        if exist_image_name:
            exist_image_name.append(data["baseUrl"])
        else:
            air_bnb_data["Image_url"][image_name] = [data["baseUrl"]]
    
    air_bnb_data["Place_offers"] = {}
    offer_list = dict_data["niobeClientData"][0][1]["data"]["presentation"]["stayProductDetailPage"]["sections"]["sections"][21]["section"]["seeAllAmenitiesGroups"]
    for data in offer_list:
        air_bnb_data["Place_offers"][data["title"].replace(" ","_")] = []
        for sub_data in data["amenities"]:
            air_bnb_data["Place_offers"][data["title"].replace(" ","_")].append(sub_data["title"])

    air_bnb_data["Host"] = {}
    air_bnb_data["Host"]["Name"] = dict_data["niobeClientData"][0][1]["data"]["presentation"]["stayProductDetailPage"]["sections"]["sections"][8]["section"]["cardData"]["name"]
    host_detail_list = dict_data["niobeClientData"][0][1]["data"]["presentation"]["stayProductDetailPage"]["sections"]["sections"][8]["section"]["cardData"]["stats"]
    for i in range(len(host_detail_list)):
        air_bnb_data["Host"][host_detail_list[i]["label"].replace(" ","_")] = host_detail_list[i]["value"]    
    air_bnb_data["Host"]["about"] = {}
    host_about_list = dict_data["niobeClientData"][0][1]["data"]["presentation"]["stayProductDetailPage"]["sections"]["sections"][8]["section"]["hostHighlights"]
    for data in host_about_list:
        about_split = data["title"].split(": ")
        air_bnb_data["Host"]["about"][about_split[0].replace(" ","_")] = about_split[1]
    air_bnb_data["Host"]["Picture_url"] = dict_data["niobeClientData"][0][1]["data"]["presentation"]["stayProductDetailPage"]["sections"]["sections"][8]["section"]["cardData"]["profilePictureUrl"]

    air_bnb_data["Co_hosts"] = []
    cohosts_detail_list = dict_data["niobeClientData"][0][1]["data"]["presentation"]["stayProductDetailPage"]["sections"]["sections"][8]["section"]["cohosts"]
    for data in cohosts_detail_list:
        co_host_dict = {"Name" : data["name"]}
        co_host_dict["Picture_url"] = data["profilePictureUrl"].split("?")[0]
        air_bnb_data["Co_hosts"].append(co_host_dict) 
    air_bnb_data["Host_details"] = dict_data["niobeClientData"][0][1]["data"]["presentation"]["stayProductDetailPage"]["sections"]["sections"][8]["section"]["hostDetails"]
    return air_bnb_data

def dict_to_json(extract_dict_data, file_path):
    with open(file_path, "w") as f:
        json.dump(extract_dict_data, f,indent=4)
    return f"Data vaidate successfully."



file_path = "/home/vishal/Development/CompanyProject/Actowiz/json_data_validation/" + "air_bnb.json"
print("file path : ", file_path)
dict_data = json_to_dict(file_path)
# print(dict_data)
print(type(dict_data))
extract_dict_data = extract_data(dict_data)



destination_file_path = "/home/vishal/Development/CompanyProject/Actowiz/json_data_validation/" + "validate_data.json"
result = dict_to_json(extract_dict_data,destination_file_path)

print(result)