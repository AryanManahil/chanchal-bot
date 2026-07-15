import { useState } from "react";
import { Button, Card, Input, message } from "antd";
import { useNavigate, Link } from "react-router-dom";

import { login } from "../api/auth";
import { useAuthStore } from "../store/authStore";

export default function Login() {
  const navigate = useNavigate();

  const setAuth = useAuthStore((state) => state.setAuth);

  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);

  const handleLogin = async () => {
    try {
      setLoading(true);

      const res = await login(email, password);

      // Save user & JWT
      setAuth(res.user, res.access_token);

      message.success("Login successful");

      // Redirect to dashboard
      navigate("/dashboard", { replace: true });

    } catch (err: any) {
      message.error(
        err?.response?.data?.detail || "Login failed"
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      style={{
        display: "flex",
        justifyContent: "center",
        marginTop: 100,
      }}
    >
      <Card title="Login" style={{ width: 400 }}>
        <Input
          placeholder="Email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          style={{ marginBottom: 10 }}
        />

        <Input.Password
          placeholder="Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          style={{ marginBottom: 20 }}
        />

        <Button
          type="primary"
          block
          loading={loading}
          onClick={handleLogin}
        >
          Login
        </Button>

        <div
          style={{
            marginTop: 16,
            textAlign: "center",
          }}
        >
          Don't have an account?{" "}
          <Link to="/register">Register</Link>
        </div>
      </Card>
    </div>
  );
}