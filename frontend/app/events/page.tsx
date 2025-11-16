'use client'

import { useQuery } from 'react-query'
import Link from 'next/link'
import { eventsApi } from '@/lib/api'

export default function EventsPage() {
  const { data, isLoading, error } = useQuery('events', () =>
    eventsApi.list().then((res) => res.data)
  )

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading events...</div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl text-red-600">Error loading events</div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-primary-600 text-white p-4">
        <div className="container mx-auto">
          <Link href="/" className="text-sm hover:underline mb-2 block">
            ← Back to Home
          </Link>
          <h1 className="text-3xl font-bold">Events</h1>
        </div>
      </header>

      <main className="container mx-auto p-8">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {data && data.length > 0 ? (
            data.map((event: any) => (
              <Link
                key={event.id}
                href={`/events/${event.id}`}
                className="block p-6 bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow"
              >
                {event.image_url && (
                  <img
                    src={event.image_url}
                    alt={event.name}
                    className="w-full h-48 object-cover rounded mb-4"
                  />
                )}
                <h2 className="text-2xl font-semibold mb-2">{event.name}</h2>
                <p className="text-gray-600">{event.description}</p>
                <div className="mt-4 text-primary-600 font-semibold">
                  View Details →
                </div>
              </Link>
            ))
          ) : (
            <div className="col-span-full text-center py-12">
              <p className="text-gray-600 text-xl">No events available</p>
            </div>
          )}
        </div>
      </main>
    </div>
  )
}
