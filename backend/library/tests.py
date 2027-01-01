from django.test import TestCase
from .models import Book, Member
from django.test import Client


class BorrowBookTest(TestCase):

    def setUp(self):
        self.client = Client()

        self.member = Member.objects.create(
            name="Ada Obi",
            email="adaobi@example.com"
        )

        self.book = Book.objects.create(
            title="Things Fall Apart",
            author="Chinua Achebe",
            available=False
        )

    def test_cannot_borrow_book_already_on_loan(self):
        response = self.client.post(
            "/api/borrow/",
            data={
                "member_id": self.member.id,
                "book_id": self.book.id
            },
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 400)
        self.assertJSONEqual(
            response.content,
            {"message": "This book is already on loan"}
        )