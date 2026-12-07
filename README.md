# Meme Generator

A web application that lets you upload an image, enter top and bottom text,
and generate a meme in the classic format.

## Technologies
- **Python 3.12**
- **Flask**: web framework (form, file upload, returning the result)
- **Pillow**: image processing and text drawing
- **Docker**: running the application in a container

## How it works
1. The user uploads an image and enters text through an HTML form.
2. Flask receives the file (`POST /generate`).
3. Pillow draws the top and bottom text on the image (white text with a black outline).
4. The application returns the generated meme, which is displayed in the browser.

## Running with Docker
```bash
docker build -t meme-generator .
docker run -p 5000:5000 meme-generator
```
The application is available at http://localhost:5000.

## Running with Docker Compose
```bash
docker compose up
```
