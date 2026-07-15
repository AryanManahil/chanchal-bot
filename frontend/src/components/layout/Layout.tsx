import { Layout, Avatar, Dropdown, Space, Typography } from "antd";
import {
  UserOutlined,
  LogoutOutlined,
} from "@ant-design/icons";
import { Outlet, useNavigate } from "react-router-dom";
import Sidebar from "./Sidebar";
import { useAuthStore } from "../../store/authStore";

const { Header, Content } = Layout;
const { Text } = Typography;

export default function AppLayout() {
  const navigate = useNavigate();

  const { user, logout } = useAuthStore();

  const items = [
    {
      key: "profile",
      label: (
        <Space>
          <UserOutlined />
          Profile
        </Space>
      ),
    },
    {
      key: "logout",
      danger: true,
      label: (
        <Space>
          <LogoutOutlined />
          Logout
        </Space>
      ),
    },
  ];

  const onMenuClick = ({ key }: { key: string }) => {
    if (key === "logout") {
      logout();
      navigate("/login");
    }

    if (key === "profile") {
      navigate("/settings");
    }
  };

  return (
    <Layout style={{ minHeight: "100vh" }}>
      <Sidebar />

      <Layout>

        <Header
          style={{
            background: "#fff",
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            padding: "0 24px",
            borderBottom: "1px solid #f0f0f0",
          }}
        >
          <Text strong style={{ fontSize: 18 }}>
            Chanchal Forex SaaS
          </Text>

          <Dropdown
            menu={{
              items,
              onClick: onMenuClick,
            }}
          >
            <Space style={{ cursor: "pointer" }}>
              <Avatar icon={<UserOutlined />} />
              <Text>{user?.email}</Text>
            </Space>
          </Dropdown>
        </Header>

        <Content
          style={{
            margin: 24,
            padding: 24,
            background: "#fff",
            borderRadius: 8,
            minHeight: 280,
          }}
        >
          <Outlet />
        </Content>

      </Layout>
    </Layout>
  );
}