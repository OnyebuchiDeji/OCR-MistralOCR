#### Date: 14th September, 2025


##  Document Parsing with Mistral OCR

Mistral OCR can be used to extract information from complex pdf documents and images and convert them into markdown.

Mistral OCR can be more useful or better than Tesseract, for example, because of the quality of its output.

### Setup Process

1.  Got to `mistral.ai`
2.  Make an account.
3.  In console, create your api key and copy.
4.  In your working environment's python file, save assign the api key to a variable or in a .env file
    +   In the .env file, it can be saved this way:
        `MISTRAL_API_KEY = <your_api_key>`
5.  Install mistralai and dotenv libraries: `pip install mistralai python-dotenv`
6.  Install Tesseract and add it's base directory to PATH and `tessdata` directory as a new environment variable named
    `TESSDATA_PREFIX`
7.  Install pdf2image:
    +   Install wrapper: `pip install pdf2image`
    +   Install Poppler as Directed [in this GitHub](https://github.com/Belval/pdf2image?tab=readme-ov-file)
        ```
            Windows
            
            Windows users will have to build or download poppler for Windows. I recommend [@oschwartz10612 version](https://github.com/oschwartz10612/poppler-windows/releases/) which is the most up-to-date. You will then have to add the bin/ folder to PATH or use poppler_path = r"C:\path\to\poppler-xx\bin" as an argument in convert_from_path.
        ```


### References
**"Mistral OCR: Best Model For Document Parsing?!", NeuralNine (2025) [Youtube]**

####    Done: 14th September, 2025