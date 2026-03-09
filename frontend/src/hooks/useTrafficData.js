import { useState, useEffect } from "react";
import { getTrafficData } from "../api/trafficApi";

export default function useTrafficData() {

  const [data, setData] = useState(null);

  const fetchData = async () => {
    try {
      const res = await getTrafficData();
      setData(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  useEffect(() => {

    fetchData();

    const interval = setInterval(fetchData, 3000);

    return () => clearInterval(interval);

  }, []);

  return data;
}