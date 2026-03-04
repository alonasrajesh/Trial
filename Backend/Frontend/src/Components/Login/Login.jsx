import React, { useState } from 'react'
import API from '../../Data/axios'
import {Link,useNavigate} from 'react-router-dom'
import './Login.css'

const Login = () => {

    const navigate = useNavigate()
    const [formData,setFormData] = useState({
        username : '',
        password : ''

    })

     const handleChange = (e) => {
        setFormData ({
            ...formData,
            [e.target.name] : e.target.value
        })
     }

     const handleSubmit = async (e) => {
        e.preventDefault()  

        try {
    const res = await API.post('token/', {
      username: formData.username,
      password: formData.password
    })
    
    localStorage.setItem('access', res.data.access)
    localStorage.setItem('refresh', res.data.refresh)

    alert('Login Successful')
    navigate('/')
  } catch (error) {
    console.log(error.response?.data)
    alert('Login Failed')
  }
}

  return (
    <>
      <div className="login-container">
        <form className="login-form" onSubmit={handleSubmit}>
            <h2>Login</h2>

            <input 
            type="text" 
            name='username'
            value={formData.username}
            placeholder='Enter Username'
            onChange={handleChange}
            required
            />
            <br />
            <br />
            <input 
            type="password" 
            name='password'
            value={formData.password}
            placeholder='Enter Password'
            onChange={handleChange}
            required
            />
            <br />
            <br />

            <button type="submit">Login</button>

            <p>
                Already have an account ? <Link to='/login'>Sign in</Link>
            </p>
        </form>
      </div>
    </>
  )
}

export default Login
