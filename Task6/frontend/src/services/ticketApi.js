
const BASE_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

// Convert backend data into frontend data
const fromApi = (t) => ({
  id: t.ticket_id ?? t.id,
  ticket_id: t.ticket_id,
  requester: t.customer_name,
  issue: t.issue,
  category: t.category_name ?? t.category,
  status: t.status,
});

// Data required when creating a ticket
const toCreateApi = (t) => ({
  ticket_id: t.ticket_id,
  customer_name: t.requester,
  issue: t.issue,
  category_name: t.category,
  status: t.status,
});

// Data required when updating a ticket
const toUpdateApi = (t) => ({
  customer_name: t.requester,
  issue: t.issue,
  status: t.status,
});

async function request(path, options = {}) {
  let response;

  try {
    response = await fetch(`${BASE_URL}${path}`, {
      headers: { "Content-Type": "application/json" },
      ...options,
    });
  } catch {
    throw new Error("Unable to connect to server.");
  }

  if (!response.ok) {
    if (response.status === 404) {
      throw new Error("Ticket not found.");
    }

    let detail = `Request failed (${response.status}).`;

    try {
      const body = await response.json();

      if (typeof body.detail === "string") {
        detail = body.detail;
      } else if (Array.isArray(body.detail)) {
        detail = body.detail
          .map((d) => `${d.loc?.slice(-1)[0]}: ${d.msg}`)
          .join("; ");
      }
    } catch {
      // Response has no JSON body
    }

    throw new Error(detail);
  }

  return response.json();
}

export async function getTickets() {
  const data = await request("/tickets");
  const list = Array.isArray(data) ? data : data.tickets ?? [];

  return list.map(fromApi);
}

export async function getTicket(id) {
  return fromApi(await request(`/tickets/${encodeURIComponent(id)}`));
}

export function createTicket(ticket) {
  return request("/tickets", {
    method: "POST",
    body: JSON.stringify(toCreateApi(ticket)),
  });
}

export function updateTicket(id, ticket) {
  return request(`/tickets/${encodeURIComponent(id)}`, {
    method: "PUT",
    body: JSON.stringify(toUpdateApi(ticket)),
  });
}
