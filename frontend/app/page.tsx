import Link from 'next/link'

export default function Home() {
  return (
    <div className="min-h-screen flex flex-col">
      <header className="bg-primary-600 text-white p-4">
        <div className="container mx-auto">
          <h1 className="text-3xl font-bold">Take My Money</h1>
          <p className="text-primary-100">Event ticketing and subscription management</p>
        </div>
      </header>

      <main className="flex-1 container mx-auto p-8">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          <Link href="/events" className="block p-6 bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow">
            <h2 className="text-2xl font-semibold mb-2">Browse Events</h2>
            <p className="text-gray-600">Discover and purchase tickets to upcoming events</p>
          </Link>

          <Link href="/subscriptions" className="block p-6 bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow">
            <h2 className="text-2xl font-semibold mb-2">Subscriptions</h2>
            <p className="text-gray-600">Subscribe to access exclusive benefits</p>
          </Link>

          <Link href="/tickets" className="block p-6 bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow">
            <h2 className="text-2xl font-semibold mb-2">My Tickets</h2>
            <p className="text-gray-600">View and manage your purchased tickets</p>
          </Link>

          <Link href="/auth/login" className="block p-6 bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow">
            <h2 className="text-2xl font-semibold mb-2">Login</h2>
            <p className="text-gray-600">Access your account</p>
          </Link>

          <Link href="/auth/register" className="block p-6 bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow">
            <h2 className="text-2xl font-semibold mb-2">Register</h2>
            <p className="text-gray-600">Create a new account</p>
          </Link>

          <Link href="/admin" className="block p-6 bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow">
            <h2 className="text-2xl font-semibold mb-2">Admin</h2>
            <p className="text-gray-600">Manage events and view reports</p>
          </Link>
        </div>
      </main>

      <footer className="bg-gray-800 text-white p-4 mt-8">
        <div className="container mx-auto text-center">
          <p>&copy; 2024 Take My Money. All rights reserved.</p>
        </div>
      </footer>
    </div>
  )
}
