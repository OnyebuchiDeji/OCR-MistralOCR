"""
    Demonstration of using MistralAI to parse pdfs and convert into markdown.

    It parses most features like images, tables, LaTeX (for formulas)
"""

import os

from dotenv import load_dotenv

from mistralai import Mistral


#   load api key
load_dotenv()

#   Create client to upload
client = Mistral(api_key=os.getenv('MISTRAL_API_KEY'))

uploaded_file = client.files.upload(
    file = {
        'file_name': "./res/test.pdf",
        'content': open("test.pdf", "rb")
    },
    purpose="ocr"
)

#   get url from the file
file_url = client.files.get_signed_url(file_id=uploaded_file.id)


#   request to get file from specified url after performing ocr
"""
    the base64 means the image response will be included in the data of the uri encoded as base64

    If you want to work on an online pdf file, just enter its url into the `document_url` key's value
        E.g.: 'document_url': "https://arxiv.org/pdf/1706.03762"

    Instead of uploading and using the url of the file uploaded to mistral's server
    as shown above.
"""
response = client.ocr.process(
    model="mistral-ocr-latest",
    document={
        'type': "document.url",
        'document_url': file_url.url
    },
    include_image_base64=True
)

# print(response)
print(response.pages[0])    #   gives content of page with the attached base64 encoded image
print(response.pages[0].markdown)   #   text only

#   Save to file

import base64

def data_uri_to_bytes(data_uri):
    #   decode base64 string
    _, encoded = data_uri.split(",", 1)
    return base64.b64decode(encoded)

def export_image(image):
    parsed_image = data_uri_to_bytes(image.image_base64)
    with open(image.id, "wb") as file:
        file.write(parsed_image)

with open("output.md", "w") as wfs:
    for page in response.pages:
        wfs.write(page.markdown)
        for image in page.images:
            export_image(image)