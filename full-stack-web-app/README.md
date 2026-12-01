# Full-Stack Web App

**Course:** CS 290, Web Development (final portfolio assignment) · **Stack:** React, Vite, Node.js, Express, MongoDB

A multi-page personal portfolio site with a full-stack inventory feature. The front end is a React single-page app. The back end is an Express REST API that stores data in MongoDB through Mongoose.

![Screenshot of the app](frontend/smithb35-a8-screenshot.png)

## Features

- **Shirt collection (full CRUD).** View, add, edit and delete shirts stored in MongoDB, through a REST API:

  | Method | Route | Action |
  |---|---|---|
  | `POST` | `/shirts` | Create a shirt |
  | `GET` | `/shirts` | List all shirts |
  | `GET` | `/shirts/:_id` | Get one shirt |
  | `PUT` | `/shirts/:_id` | Update a shirt |
  | `DELETE` | `/shirts/:_id` | Delete a shirt |

- **Order page.** A pet-product table with quantity controls built from reusable React components.
- **Gallery.** Screenshots of past coding projects, plus photos and video from my travels.
- **Topics page.** Notes on web development concepts.
- **Client-side routing** with React Router, and a Vite dev-server proxy to the API.

## Project structure

```
backend/
  shirts-controller.mjs   Express routes and validation
  shirts-model.mjs        Mongoose schema and database functions
  test-requests.http      sample API requests
frontend/
  src/App.jsx             routes and layout
  src/modules/            page components
  src/modules/shirts/     shirt list, add and edit components
```

## How to run

You'll need Node.js and a MongoDB database, for example a free MongoDB Atlas cluster.

```bash
# back end
cd backend
cp .env.example .env    # then add your own MongoDB connection string
npm install
npm start               # runs on port 3000

# front end, in a second terminal
cd frontend
npm install
npm run dev
```
