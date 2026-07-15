import {
  Button,
  Form,
  Space,
  message,
  Spin,
  Card,
  Row,
  Col,
} from "antd";

import {
  SaveOutlined,
  ReloadOutlined,
} from "@ant-design/icons";

import {
  useEffect,
  useState,
} from "react";


import riskApi from "../api/risks";


import type {
  RiskSettings,
} from "../types/risk";


import {
  defaultRiskSettings,
} from "../constants/defaultRisk";


// Components
import PositionSizeCard from "../components/risk/PositionSizeCard";
import TradeProtectionCard from "../components/risk/TradeProtectionCard";
import DailyLimitCard from "../components/risk/DailyLimitCard";
import PositionLimitCard from "../components/risk/PositionLimitCard";
import PermissionCard from "../components/risk/PermissionCard";
import EmergencyCard from "../components/risk/EmergencyCard";



export default function Risk() {


  const [form] =
    Form.useForm<RiskSettings>();


  const [loading,setLoading] =
    useState(false);


  const [saving,setSaving] =
    useState(false);



  useEffect(()=>{

    loadRisk();

  },[]);




  // ======================================
  // LOAD USER RISK SETTINGS
  // ======================================

  const loadRisk = async()=>{


    setLoading(true);


    try{


      const data =
        await riskApi.get();



      form.setFieldsValue(
        data
      );


    }
    catch(error){


      console.error(
        "Risk load error",
        error
      );


      form.setFieldsValue(
        defaultRiskSettings
      );


      message.warning(
        "Using default risk settings"
      );


    }
    finally{


      setLoading(false);


    }

  };





  // ======================================
  // RESET
  // ======================================

  const handleReset = ()=>{


    form.setFieldsValue(
      defaultRiskSettings
    );


    message.info(
      "Risk settings reset"
    );


  };





  // ======================================
  // SAVE
  // ======================================

  const handleSave = async()=>{


    try{


      const values =
        await form.validateFields();



      setSaving(true);



      await riskApi.update(
        values
      );



      message.success(
        "Risk settings saved successfully"
      );



    }
    catch(error){


      console.error(
        "Save risk error",
        error
      );


      message.error(
        "Failed to save risk settings"
      );


    }
    finally{


      setSaving(false);


    }

  };





  return (

    <Spin spinning={loading}>


      <Card>


        <Space
          style={{
            marginBottom:20,
          }}
        >


          <Button
            icon={
              <ReloadOutlined/>
            }
            onClick={
              handleReset
            }
          >

            Reset

          </Button>




          <Button
            type="primary"
            icon={
              <SaveOutlined/>
            }
            loading={
              saving
            }
            onClick={
              handleSave
            }
          >

            Save Settings

          </Button>


        </Space>





        <Form
          form={form}
          layout="vertical"
        >



          <Row
            gutter={[
              16,
              16
            ]}
          >



            <Col
              xs={24}
              lg={12}
            >

              <PositionSizeCard />

            </Col>




            <Col
              xs={24}
              lg={12}
            >

              <TradeProtectionCard />

            </Col>




            <Col
              xs={24}
              lg={12}
            >

              <DailyLimitCard />

            </Col>




            <Col
              xs={24}
              lg={12}
            >

              <PositionLimitCard />

            </Col>




            <Col
              xs={24}
              lg={12}
            >

              <PermissionCard />

            </Col>




            <Col
              xs={24}
              lg={12}
            >

              <EmergencyCard />

            </Col>



          </Row>



        </Form>


      </Card>


    </Spin>

  );

}