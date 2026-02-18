<?php
class Student {
    private $data = [];

    // Runs when setting a value to an undeclared property
    public function __set($key, $value) {
        $this->data[$key] = $value;
    }

    // Runs when accessing an undeclared property
    public function __get($key) {
        return $this->data[$key];
    }
}

$std = new Student();
$std->name = "Ravi";     // __set() will be called
echo $std->name;         // __get() will be called
?>
