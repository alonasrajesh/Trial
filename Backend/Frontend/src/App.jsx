import React from 'react'
import { BrowserRouter as Router , Routes , Route } from 'react-router-dom'
import Register from './Components/Register/Register'
import Login from './Components/Login/Login'
import Home from './Pages/Home/Home'
const App = () => {
  return (
    <>
      <Router>
        <Routes>
            <Route path='/' element = {<Home/>}/>
            <Route path='/register' element = {<Register/>}/>
            <Route path='/login' element = {<Login/>}/>
        </Routes>
      </Router>
    </>
  )
}

export default App