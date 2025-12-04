import { useState } from "react";
import { sendMessage } from "../lib/api";

export default function useChat() {
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const send = async (text) => {
    const userMessage = { role: "user", content: text };
    setMessages((prev) => [...prev, userMessage]);
    setLoading(true);

    const response = await sendMessage(text);

    const botMessage = { role: "assistant", content: response };
    setMessages((prev) => [...prev, botMessage]);
    setLoading(false);
  };

  return { messages, send, loading };
}
