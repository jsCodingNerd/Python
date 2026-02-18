<?php
if(isset($_GET['b1']))
{
    if($_GET["tf1"] != "")
    {
        if($_GET["tf1"]%2 == 0)
        {
            echo "The number is even";
        }
        else {
            echo "The number is odd";
        }
    }
    else {
        echo "Please enter a number";
    }
}
?>
<html>
    <body>
        <Form method="get" >
            Enter any number : <input type="text" name = "tf1" >
            <input type = "submit" name = "b1" value = "Check" >
        </Form>
        <br><br>
    </body>
</html>