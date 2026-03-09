import axios from "axios";

const API = axios.create({
  baseURL: "http://localhost:5000/api"
});
export const setROI = (data) => API.post("/traffic/set-roi", data);
export const getTrafficData = () => API.get("/traffic/data");