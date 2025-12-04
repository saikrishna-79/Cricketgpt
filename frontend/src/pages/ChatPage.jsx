import ChatMessage from "../components/ChatMessage";
import ChatInput from "../components/ChatInput";
import Sidebar from "../components/Sidebar";
import Loader from "../components/Loader";
import useChat from "../hooks/useChat";

export default function ChatPage() {
  const { messages, send, loading } = useChat();

  return (
    <div className="flex h-screen">
      <Sidebar onSelect={send} />

      <div className="flex flex-col flex-1">
        <div className="flex-1 p-5 overflow-y-auto space-y-3">
          {messages.map((msg, i) => (
            <ChatMessage key={i} role={msg.role} content={msg.content} />
          ))}

          {loading && <Loader />}
        </div>

        <ChatInput onSend={send} />
      </div>
    </div>
  );
}
