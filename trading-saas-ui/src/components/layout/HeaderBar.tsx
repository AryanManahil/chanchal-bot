import { Layout, Avatar, Dropdown, Space } from "antd";
import { UserOutlined } from "@ant-design/icons";
import { useNavigate } from "react-router-dom";
import { useAuthStore } from "../../store/authStore";

const { Header } = Layout;

export default function Headerbar() {
  const navigate = useNavigate();
  const logout = useAuthStore((s) => s.logout);

  return (
    <Header
      style={{
        background: "#fff",
        display: "flex",
        justifyContent: "flex-end",
        alignItems: "center",
        paddingRight: 30,
      }}
    >
      <Dropdown
        menu={{
          items: [
            {
              key: "profile",
              label: "Profile",
              onClick: () => navigate("/profile"),
            },
            {
              key: "logout",
              label: "Logout",
              onClick: () => {
                logout();
                navigate("/login");
              },
            },
          ],
        }}
      >
        <Space style={{ cursor: "pointer" }}>
          <Avatar icon={<UserOutlined />} />
        </Space>
      </Dropdown>
    </Header>
  );
}