'use client'

import { useQuery } from 'react-query'
import Link from 'next/link'
import { ticketsApi } from '@/lib/api'
import { useAuthStore } from '@/lib/auth'
import { useRouter } from 'next/navigation'

export default function TicketsPage() {
  const router = useRouter()
  const user = useAuthStore((state) => state.user)

  if (!user) {
    router.push('/auth/login')
    return null
  }

  const { data, isLoading, error } = useQuery('tickets', () =>
    ticketsApi.list().then((res) => res.data)
  )

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading tickets...</div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl text-red-600">Error loading tickets</div>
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
          <h1 className="text-3xl font-bold">My Tickets</h1>
        </div>
      </header>

      <main className="container mx-auto p-8">
        <div className="bg-white rounded-lg shadow-md p-8">
          {data && data.length > 0 ? (
            <div className="space-y-4">
              {data.map((ticket: any) => (
                <div
                  key={ticket.id}
                  className="border border-gray-200 rounded-lg p-4"
                >
                  <div className="flex justify-between items-start">
                    <div>
                      <h3 className="text-lg font-semibold">
                        Ticket #{ticket.id}
                      </h3>
                      <p className="text-gray-600">
                        Performance ID: {ticket.performance_id}
                      </p>
                      <p className="text-gray-600">
                        Status:{' '}
                        <span
                          className={`font-semibold ${
                            ticket.status === 'purchased'
                              ? 'text-green-600'
                              : ticket.status === 'waiting'
                              ? 'text-yellow-600'
                              : 'text-red-600'
                          }`}
                        >
                          {ticket.status}
                        </span>
                      </p>
                    </div>
                    <div className="text-right">
                      <p className="text-xl font-bold">
                        ${(ticket.price_cents / 100).toFixed(2)}
                      </p>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center py-12">
              <p className="text-gray-600 text-xl mb-4">
                You don't have any tickets yet
              </p>
              <Link
                href="/events"
                className="text-primary-600 hover:text-primary-700 font-semibold"
              >
                Browse Events →
              </Link>
            </div>
          )}
        </div>
      </main>
    </div>
  )
}
