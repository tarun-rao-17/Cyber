import React, { useEffect, useState } from 'react'
import API from '../services/api';


export default function Dashboard({onLogout}) {

    const[files,setFiles]=useState([])
    const[message,setMessage]=useState("")

    const fetchFiles=async()=>{
        try{
            // In Dashboard.jsx
            const res = await API.get('/files/list'); // ✅ Correct path
            setFiles(res.data.files)
        }
        catch(err){
            setMessage(err.response?.data?.error || "Failed to fetch files")
        }
    }

    useEffect(()=>{
        fetchFiles()
    },[])

    const handleUpload=async(e)=>{
        const file=e.target.files[0]
        const formData=new FormData()
        formData.append('file',file)

        try{
            const  res=await API.post('/files/upload',formData,{
                headers:{'Content-Type':'multipart/form-data'}
            })
            setMessage(res.data.message)
            fetchFiles()
        }
        catch(err){
            setMessage(err.response?.data?.error || "File upload failed")
        }
    }

    const handleDownload = (fileId, filename) => {
    API.get(`/files/download/${fileId}`, { responseType: "blob" })
      .then((res) => {
        const url = window.URL.createObjectURL(new Blob([res.data]));
        const link = document.createElement("a");
        link.href = url;
        link.setAttribute("download", filename);
        document.body.appendChild(link);
        link.click();
      })
      .catch(() => setMessage("Download failed"));
  };


  const handleDelete=(fileId)=>{
    API.delete(`/files/delete/${fileId}`)
      .then(() => {
        setMessage("File deleted successfully");
        fetchFiles();
      })
      .catch(() => setMessage("File deletion failed"));
  }

  return (
    <div className="dashboard">
      <h2>Dashboard</h2>
      <input type="file" onChange={handleUpload} />
      <p>{message}</p>

      <h3>My Files</h3>
      <ul>
        {files.map((file) => (
          <li key={file.id}>
            {file.filename} - {new Date(file.uploaded_at).toLocaleString()}{" "}
            <button onClick={() => handleDownload(file.id, file.filename)}>Download</button>
            <button onClick={() => handleDelete(file.id)}>Delete</button>
          </li>
        ))}
      </ul>
      <button onClick={() => { localStorage.removeItem("token"); onLogout(); }}>Logout</button>
    </div>
  );

    }
