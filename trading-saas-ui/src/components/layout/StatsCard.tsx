import { Card, Statistic } from "antd";

type Props = {
    title:string;
    value:number;
    precision?:number;
    color?:string;
}

export default function StatsCard({
title,
value,
precision,
color
}:Props){

return(

<Card>

<Statistic
title={title}
value={value}
precision={precision}
valueStyle={{color}}
/>

</Card>

)

}