from flask_restful import Resource, reqparse
from models.book import books

parser = reqparse.RequestParser()
parser.add_argument("title", type=str, required=True)
parser.add_argument("author", type=str, required=True)


class BookListResource(Resource):
    def get(self):
        """
        Get all books
        ---
        responses:
          200:
            description: List of books
        """
        return books, 200

    def post(self):
        """
        Create a new book
        ---
        parameters:
          - name: body
            in: body
            schema:
              properties:
                title:
                  type: string
                author:
                  type: string
        responses:
          201:
            description: Book created
        """
        data = parser.parse_args()

        book = {
            "id": len(books) + 1,
            "title": data["title"],
            "author": data["author"]
        }

        books.append(book)
        return book, 201


class BookResource(Resource):
    def get(self, book_id):
        """
        Get book by ID
        ---
        parameters:
          - name: book_id
            in: path
            type: integer
        responses:
          200:
            description: A book
          404:
            description: Not found
        """
        for book in books:
            if book["id"] == book_id:
                return book, 200

        return {"message": "Book not found"}, 404

    def delete(self, book_id):
        """
        Delete book
        ---
        parameters:
          - name: book_id
            in: path
            type: integer
        responses:
          200:
            description: Deleted
        """
        global books
        books = [b for b in books if b["id"] != book_id]
        return {"message": "Deleted"}, 200