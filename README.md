# Take My Money - Version 2.0

Event ticketing and subscription management system built with **React/Next.js** (frontend) and **Python/FastAPI** (backend).

> **Original Source**: Based on "Take My Money: Accepting Payments on the Web" by Noel Rappin, published by the Pragmatic Bookshelf.
> Visit http://www.pragmaticprogrammer.com/titles/nrwebpay for more book information.

## 🚀 Migration Status

This project has been **fully migrated** from Ruby on Rails to a modern JavaScript/Python stack:
- ✅ All 13 chapters completed
- ✅ Migrated from Rails 5.1.4 to FastAPI + Next.js 14
- ✅ All core features preserved

**Current Tech Stack:**
- **Frontend**: React/Next.js 14 with TypeScript
- **Backend**: Python 3.11+ / FastAPI
- **Database**: PostgreSQL 10+
- **Payment Processing**: Stripe & PayPal
- **State Management**: Zustand + React Query
- **Styling**: Tailwind CSS

## 📁 Project Structure

```
take-my-money/
├── backend/              # FastAPI backend
│   ├── alembic/         # Database migrations
│   ├── app/
│   │   ├── api/         # API routes and endpoints
│   │   ├── core/        # Core configuration and security
│   │   ├── db/          # Database configuration
│   │   ├── models/      # SQLAlchemy models (13 tables)
│   │   ├── schemas/     # Pydantic schemas
│   │   └── services/    # Business logic (Stripe, PayPal, Cart, Tax)
│   ├── tests/           # pytest tests
│   └── main.py          # Application entry point
│
├── frontend/            # Next.js frontend
│   ├── app/             # Next.js 14 app directory
│   │   ├── auth/        # Authentication (login, register)
│   │   ├── events/      # Event browsing and details
│   │   ├── tickets/     # Ticket management
│   │   └── page.tsx     # Home page
│   ├── lib/             # API client and utilities
│   └── package.json
│
└── .circleci/           # CI/CD with Python + Node.js
```

## ✨ Features

### Core Functionality
- ✅ **Event & Ticket Management**: Browse events, purchase tickets, manage performances
- ✅ **Payment Processing**: Stripe and PayPal integration with refund support
- ✅ **Subscription System**: Recurring billing with plan management
- ✅ **Affiliate Program**: Stripe Connect for revenue sharing
- ✅ **Shopping Cart**: Full cart workflow with discounts and tax calculation
- ✅ **User Authentication**: JWT-based auth with role-based access control
- ✅ **Admin Features**: Event management, user administration, revenue reporting

### Payment Methods
- **Stripe**: Credit cards, subscriptions, Connect (for affiliates)
- **PayPal**: Alternative payment gateway
- **Cash/Invoice**: Admin-entered payments

## 🛠️ Quick Start

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your database and API keys

# Setup database
createdb take_my_money
alembic upgrade head

# Run development server
uvicorn main:app --reload
```

API available at: **http://localhost:8000**
API docs: **http://localhost:8000/docs**

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.example .env.local
# Edit .env.local with API URL and Stripe key

# Run development server
npm run dev
```

Frontend available at: **http://localhost:3000**

## 🧪 Testing

### Backend
```bash
cd backend
pytest                 # Run all tests
pytest -v              # Verbose
pytest --cov=app       # With coverage
```

### Frontend
```bash
cd frontend
npm test               # Run tests
npm run type-check     # TypeScript validation
npm run lint           # Linting
```

## 📊 API Endpoints

All endpoints are prefixed with `/api/v1`:

- **Auth**: `/auth/register`, `/auth/login`
- **Users**: `/users/me`, `/users/{id}`
- **Events**: `/events/`, `/events/{id}`
- **Tickets**: `/tickets/`, `/tickets/{id}`
- **Payments**: `/payments/`, `/payments/{id}`
- **Subscriptions**: `/subscriptions/`, `/subscriptions/plans`
- **Affiliates**: `/affiliates/`, `/affiliates/{id}`

Full API documentation available at `/docs` endpoint.

## 🔧 Environment Variables

### Backend (.env)
```env
DATABASE_URL=postgresql://user:pass@localhost/take_my_money
SECRET_KEY=your-secret-key
STRIPE_SECRET_KEY=sk_test_xxx
PAYPAL_CLIENT_ID=xxx
REDIS_URL=redis://localhost:6379/0
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY=pk_test_xxx
```

## 📚 Documentation

- **[MIGRATION.md](./MIGRATION.md)** - Detailed migration guide from Rails to FastAPI/Next.js
- **[API Docs](http://localhost:8000/docs)** - Interactive API documentation (Swagger)
- **Inline comments** - Extensive code documentation

## 🏗️ Architecture

### Database Models (13 Tables)
- `users`, `events`, `performances`, `tickets`
- `payments`, `payment_line_items`
- `subscriptions`, `plans`
- `shopping_carts`, `subscription_carts`
- `discount_codes`, `affiliates`, `addresses`
- `day_revenues`

### Services
- **StripeService**: Payment processing, subscriptions, Connect
- **PayPalService**: Alternative payments
- **CartService**: Shopping cart logic
- **TaxService**: Tax calculation

## 🚢 Deployment

### Production Backend
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Production Frontend
```bash
npm run build
npm start
```

## 📈 Migration from Rails

**Original Stack**: Ruby 2.5.0, Rails 5.1.4, PostgreSQL 10.1, RSpec 3.7
**New Stack**: Python 3.11+, FastAPI, Next.js 14, PostgreSQL 10+, pytest

**Key Changes**:
- ActiveRecord → SQLAlchemy
- Devise → JWT authentication
- ERB/Slim → React/TypeScript
- jQuery → React Hooks
- Sprockets → Next.js
- Bootstrap → Tailwind CSS

See [MIGRATION.md](./MIGRATION.md) for complete migration details.

## 📄 License

Based on code from "Take My Money" book by Noel Rappin.
Copyrights apply to original code. Contact Pragmatic Bookshelf for usage rights.

## 🙏 Acknowledgments

Original implementation by **Noel Rappin**
Published by **Pragmatic Bookshelf**
Migrated to modern stack: 2024