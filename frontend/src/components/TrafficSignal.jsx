export default function TrafficSignal({ signal }) {

  const color =
    signal === "GREEN"
      ? "green"
      : signal === "RED"
      ? "red"
      : "yellow";

  return (
    <div
      style={{
        width: "30px",
        height: "30px",
        borderRadius: "50%",
        backgroundColor: color,
        marginTop: "10px"
      }}
    />
  );
}