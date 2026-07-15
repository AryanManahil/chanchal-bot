import {
 Card,
 Form,
 InputNumber,
 Select,
 Switch,
 Space
} from "antd";


export default function PositionSizeCard(){

return (

<Card title="Position Size">


<Form.Item
label="Enable Risk Engine"
name="enabled"
valuePropName="checked"
>

<Switch/>

</Form.Item>



<Form.Item
label="Risk Mode"
name="risk_mode"
>

<Select
options={[
{
label:"Dynamic Risk %",
value:"DYNAMIC"
},
{
label:"Fixed Lot",
value:"FIXED"
}
]}
/>

</Form.Item>



<Form.Item
label="Risk Per Trade (%)"
name="risk_percent"
>

<InputNumber
min={0.1}
max={10}
step={0.1}
style={{
width:"100%"
}}
/>

</Form.Item>



<Form.Item
label="Fixed Lot"
name="fixed_lot"
>

<InputNumber
min={0.01}
step={0.01}
style={{
width:"100%"
}}
/>

</Form.Item>


</Card>

)

}