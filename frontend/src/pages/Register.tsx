import { useState } from "react";
import { Card, Input, Button, message } from "antd";
import { register } from "../api/auth";
import { useNavigate } from "react-router-dom";

export default function Register() {
    const nav = useNavigate();

    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");

    const submit = async () => {
        try {
            await register(email, password);

            message.success("Registration successful");

            nav("/login");
        } catch (e: any) {
            message.error(
                e.response?.data?.detail ??
                "Registration failed"
            );
        }
    };

    return (
        <div style={{
            display: "flex",
            justifyContent: "center",
            marginTop: 100
        }}>
            <Card title="Register" style={{ width: 420 }}>
                <Input
                    placeholder="Email"
                    onChange={(e)=>setEmail(e.target.value)}
                />

                <Input.Password
                    style={{marginTop:15}}
                    placeholder="Password"
                    onChange={(e)=>setPassword(e.target.value)}
                />

                <Button
                    block
                    type="primary"
                    style={{marginTop:20}}
                    onClick={submit}
                >
                    Register
                </Button>
            </Card>
        </div>
    );
}