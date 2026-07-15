import { Layout } from "antd";
import { Outlet } from "react-router-dom";

import Sidebar from "../components/layout/Sidebar";
import Headerbar from "../components/layout/Headerbar";
import Footerbar from "../components/layout/Footerbar";

const { Content } = Layout;

export default function MainLayout() {
  return (
    <Layout style={{ minHeight: "100vh" }}>
      <Sidebar />

      <Layout>
        <Headerbar />

        <Content
          style={{
            margin: 24,
            padding: 24,
            background: "#fff",
            borderRadius: 10,
          }}
        >
          <Outlet />
        </Content>

        <Footerbar />
      </Layout>
    </Layout>
  );
}