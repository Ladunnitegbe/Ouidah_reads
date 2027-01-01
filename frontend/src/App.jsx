
import { useState, useEffect } from 'react'
import './App.css'

const MEMBER_ID = 1

function App() {
  const [books, setBooks] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [message, setMessage] = useState('')

  // Fetch books from Django
 const fetchBooks = () => {
  fetch('/api/books/')
    .then((response) => {
      if (!response.ok) {
        throw new Error('Failed to fetch books')
      }
      return response.json()
    })
    .then((data) => {
      setBooks(data.books)
      setLoading(false)
    })
    .catch((error) => {
      setError(error.message)
      setLoading(false)
    })
}

  useEffect(() => {
    fetchBooks()
  }, [])

  // Borrow a book
  const borrowBook = (bookId) => {
    setMessage('')

    fetch('/api/borrow/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        member_id: MEMBER_ID,
        book_id: bookId,
      }),
    })
      .then(async (response) => {
        const data = await response.json()

        if (!response.ok) {
          throw new Error(data.message)
        }

        setMessage(data.message)
        fetchBooks()
      })
      .catch((error) => {
        setMessage(error.message)
      })
  }

  if (loading) {
    return <h2>Loading books...</h2>
  }

  if (error) {
    return <p>Error: {error}</p>
  }

  return (
    <div className="app">
      <header>
        <h1>Ouidah Reads</h1>
        <p>Your library, your reading journey.</p>
      </header>

      <main>
        <h2>Available Books</h2>

        {message && <p>{message}</p>}

        <div className="book-list">
          {books.map((book) => (
            <div className="book-card" key={book.id}>
              <h3>{book.title}</h3>
              <p>Author: {book.author}</p>

              <p>
                Status:{' '}
                {book.available ? 'Available' : 'On loan'}
              </p>

              {book.available && (
                <button onClick={() => borrowBook(book.id)}>
                  Borrow Book
                </button>
              )}
            </div>
          ))}
        </div>
      </main>
    </div>
  )
}

export default App
