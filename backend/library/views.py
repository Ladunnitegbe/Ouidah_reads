
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Book, Member, Loan


def book_list(request):
    books = Book.objects.all()

    book_data = []

    for book in books:
        book_data.append({
            "id": book.id,
            "title": book.title,
            "author": book.author,
            "available": book.available
        })

    return JsonResponse({"books": book_data})


@csrf_exempt
def borrow_book(request):

    if request.method != "POST":
        return JsonResponse(
            {"message": "Only POST requests are allowed"},
            status=405
        )

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse(
            {"message": "Invalid JSON"},
            status=400
        )

    member_id = data.get("member_id")
    book_id = data.get("book_id")

    try:
        member = Member.objects.get(id=member_id)
        book = Book.objects.get(id=book_id)

    except Member.DoesNotExist:
        return JsonResponse(
            {"message": "Member not found"},
            status=404
        )

    except Book.DoesNotExist:
        return JsonResponse(
            {"message": "Book not found"},
            status=404
        )

    if not book.available:
        return JsonResponse(
            {"message": "This book is already on loan"},
            status=400
        )

    Loan.objects.create(
        member=member,
        book=book
    )

    book.available = False
    book.save()

    return JsonResponse(
        {"message": "Borrowed"},
        status=201
    )
