import {
  DashboardOutlined,
  RobotOutlined,
  SwapOutlined,
  ThunderboltOutlined,
  SafetyCertificateOutlined,
  UserOutlined,
  SettingOutlined,
  LogoutOutlined,
} from "@ant-design/icons";

import { Layout, Menu } from "antd";
import { useLocation, useNavigate } from "react-router-dom";

import { useAuthStore } from "../../store/authStore";

const { Sider } = Layout;

export default function Sidebar() {
  const navigate = useNavigate();
  const location = useLocation();

  const logout = useAuthStore((state) => state.logout);

  const items = [
    {
      key: "/dashboard",
      icon: <DashboardOutlined />,
      label: "Dashboard",
    },
    {
      key: "/bots",
      icon: <RobotOutlined />,
      label: "Bots",
    },
    {
      key: "/trades",
      icon: <SwapOutlined />,
      label: "Trades",
    },
    {
      key: "/signals",
      icon: <ThunderboltOutlined />,
      label: "Signals",
    },
    {
      key: "/risk",
      icon: <SafetyCertificateOutlined />,
      label: "Risk",
    },
    {
      key: "/profile",
      icon: <UserOutlined />,
      label: "Profile",
    },
    {
      key: "/settings",
      icon: <SettingOutlined />,
      label: "Settings",
    },
    {
      key: "logout",
      icon: <LogoutOutlined />,
      label: "Logout",
    },
  ];

  return (
    <Sider width={240}>
      <div
        style={{
          color: "#fff",
          fontSize: 22,
          fontWeight: 700,
          textAlign: "center",
          padding: 20,
        }}
      >
        Chanchal Bot
      </div>

      <Menu
        theme="dark"
        mode="inline"
        selectedKeys={[location.pathname]}
        items={items}
        onClick={({ key }) => {
          if (key === "logout") {
            logout();
            navigate("/login");
            return;
          }

          navigate(key);
        }}
      />
    </Sider>
  );
}