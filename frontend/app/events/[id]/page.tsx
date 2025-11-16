'use client'

import { useQuery } from 'react-query'
import { useParams, useRouter } from 'next/navigation'
import Link from 'next/link'
import { eventsApi } from '@/lib/api'
import { format } from 'date-fns'

export default function EventDetailPage() {
  const params = useParams()
  const router = useRouter()
  const eventId = parseInt(params.id as string)

  const { data: event, isLoading, error } = useQuery(
    ['event', eventId],
    () => eventsApi.get(eventId).then((res) => res.data)
  )

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading event...</div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl text-red-600">Error loading event</div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-primary-600 text-white p-4">
        <div className="container mx-auto">
          <Link href="/events" className="text-sm hover:underline mb-2 block">
            ← Back to Events
          </Link>
          <h1 className="text-3xl font-bold">{event.name}</h1>
        </div>
      </header>

      <main className="container mx-auto p-8">
        <div className="bg-white rounded-lg shadow-md p-8">
          {event.image_url && (
            <img
              src={event.image_url}
              alt={event.name}
              className="w-full h-64 object-cover rounded mb-6"
            />
          )}

          <div className="mb-8">
            <h2 className="text-2xl font-semibold mb-4">About</h2>
            <p className="text-gray-700">{event.description}</p>
          </div>

          <div>
            <h2 className="text-2xl font-semibold mb-4">Performances</h2>
            {event.performances && event.performances.length > 0 ? (
              <div className="space-y-4">
                {event.performances.map((performance: any) => (
                  <div
                    key={performance.id}
                    className="border border-gray-200 rounded-lg p-4 flex justify-between items-center"
                  >
                    <div>
                      <p className="font-semibold">
                        {format(new Date(performance.start_time), 'PPpp')}
                      </p>
                      {performance.end_time && (
                        <p className="text-sm text-gray-600">
                          Ends: {format(new Date(performance.end_time), 'PPpp')}
                        </p>
                      )}
                    </div>
                    <button
                      onClick={() => router.push(`/performances/${performance.id}/tickets`)}
                      className="bg-primary-600 text-white px-6 py-2 rounded-md hover:bg-primary-700 transition-colors"
                    >
                      Buy Tickets
                    </button>
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-gray-600">No performances scheduled</p>
            )}
          </div>
        </div>
      </main>
    </div>
  )
}
