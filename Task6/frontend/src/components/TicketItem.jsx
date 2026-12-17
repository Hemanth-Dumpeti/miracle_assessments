export default function TicketItem({ ticket, isEditing, onEdit }) {
  const statusClass = ticket.status.toLowerCase().replace(/\s+/g, "-");
  return (
    <tr className={isEditing ? "editing" : ""}>
      <td>{ticket.id}</td>
      <td>{ticket.requester}</td>
      <td>{ticket.issue}</td>
      <td>{ticket.category}</td>
      <td><span className={`badge ${statusClass}`}>{ticket.status}</span></td>
      <td><button className="btn sm" onClick={() => onEdit(ticket)}>Edit</button></td>
    </tr>
  );
}
