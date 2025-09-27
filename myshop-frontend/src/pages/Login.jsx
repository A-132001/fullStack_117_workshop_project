import { useState } from "react";
import { useNavigate } from "react-router-dom"
import API from "../services/api";

function Login(){
    const[form,setForm] = useState({username:"",password:""})
    const navigate = useNavigate()

    const handleSubmit = async (e) =>{
        e.preventDefault();
        const res = await API.post("accounts/login/",form)
        localStorage.setItem('token',res.data.token)
        navigate('/')
    };
    return (
        <form onSubmit={handleSubmit}>
            <input  
            value={form.username}
             placeholder="Username"  
             onChange = { (e) => setForm({...form,username:e.target.value}) }
             />
            
             <input  
             value={form.password}
             placeholder="Password"  
             onChange = { (e) => setForm({...form,password:e.target.value}) }
             />
            <button type="submit"> Login </button>
        </form>
    )
}

export default Login;