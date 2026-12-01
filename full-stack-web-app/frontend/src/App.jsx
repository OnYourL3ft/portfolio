import { useState } from 'react'
// import reactLogo from './assets/react.svg'
// import viteLogo from '/vite.svg'

import { BrowserRouter as Router, Routes, Route} from 'react-router-dom';
import './App.css'
import HomePage from './modules/HomePage.jsx'
import TopicsPage from './modules/TopicsPage.jsx'
import OrderPage from './modules/OrderPage.jsx'
import GalleryPage from './modules/GalleryPage.jsx'
import Navigation from './modules/Navigation.jsx'
import { GiSittingDog } from "react-icons/gi";
import products from './data/products.js';

import ShirtsPage from './modules/shirts/ShirtsPage.jsx';
import ShirtAdd from './modules/shirts/ShirtAdd.jsx';
import ShirtEdit from './modules/shirts/ShirtEdit.jsx';


function App() {
  const [shirt, setShirt] = useState([])

  return (
    <>
    <header>
      <h1>Brandon <GiSittingDog /> Smith</h1>
    </header>
    <Router>
    <Navigation/>
      <main>
          <section>
              <Routes>
                  <Route path="/" element={<HomePage />}></Route>
                  <Route path="/topics" element={<TopicsPage />}></Route>
                  <Route path="/order" element={<OrderPage products={products} />}></Route>
                  {/*<Route path="/contact" element={<ContactPage />}></Route>*/}
                  <Route path="/gallery" element={<GalleryPage />}></Route>
                  <Route path="/ShirtPage" element={<ShirtsPage setShirt={setShirt} />}></Route>
                  <Route path="/create" element={<ShirtAdd/>}/>
                  <Route path="/update" element={<ShirtEdit shirtToEdit={shirt} />}/>
              </Routes>
          </section>
      </main>
    </Router>
    <footer>
      <p>&copy; {new Date().getFullYear()} Brandon Smith</p>
    </footer>
      
    </>
  )
}

export default App
