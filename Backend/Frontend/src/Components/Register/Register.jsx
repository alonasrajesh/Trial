import React, { useState } from 'react'
import {Link,useNavigate} from 'react-router-dom'
import API from '../../Data/axios'
import './Register.css'

const Register = () => {

    const navigate = useNavigate()
    const [formData,setFormData] = useState({
        username : '',
        email : '',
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
            await API.post('register/',
                {
                    username : formData.username,
                    password : formData.password,
                    email : formData.email
                }
            )
            alert('Registration Successful')
            navigate('/login')
        } catch (error) {
            console.log(error.response?.data)
            alert('Registration Failed')
        }
     } 
  return (
    <>
      <div className="auth-container">
        <form className="auth-form" onSubmit={handleSubmit}>
            <h2>Register</h2>

            <input 
            type="text" 
            name='username'
            placeholder='Enter Username'
            onChange={handleChange}
            required
            />
            <br />
            <br />
            <input 
            type="email" 
            name='email'
            placeholder='Enter Email'
            onChange={handleChange}
            required
            />
            <br />
            <br />
            <input 
            type="password" 
            name='password'
            placeholder='Enter Password'
            onChange={handleChange}
            required
            />
            <br />
            <br />

            <button type="submit">Register</button>

            <p>
                Already have an account ? <Link to='/login'> Login</Link>
            </p>
        </form>
      </div>
    </>
  )
}

export default Register
