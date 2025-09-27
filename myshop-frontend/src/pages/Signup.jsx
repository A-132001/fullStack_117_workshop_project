import { useState } from "react";
import { useNavigate } from "react-router-dom"
import API from "../services/api";

function Signup(){
    const[form,setForm] = useState({username:"",password:"",email:""})
    const navigate = useNavigate()

    const handleSubmit = async (e) =>{
        e.preventDefault();
        await API.post("accounts/signup/",form)
        navigate('/login')
    };
    return (
        <form onSubmit={handleSubmit}>
            <input  
            value={form.username}
             placeholder="Username"  
             onChange = { (e) => setForm({...form,username:e.target.value}) }
             />
             <input  
             value={form.email}
             placeholder="Email"  
             onChange = { (e) => setForm({...form,email:e.target.value}) }
             />
             <input  
             value={form.password}
             placeholder="Password"  
             onChange = { (e) => setForm({...form,password:e.target.value}) }
             />
            <button type="submit"> Signup </button>
        </form>
    )
}

export default Signup;