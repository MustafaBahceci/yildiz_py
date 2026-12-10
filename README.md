# Yildiz Cizen Kaplumbaga

Bu proje ROS 2 Humble ve Turtlesim kullanilarak gelistirilmistir.

## Projenin Amaci

Kaplumbaganin (3.0, 3.0) koordinatina gitmesi ve 5 kollu yildiz cizmesi saglanmistir.

## Ozellikler

- Baslangic konumu: X = 3.0, Y = 3.0
- Baslangic acisi: 0 derece
- Yildiz kenar uzunlugu parametresi: `kenar`
- Varsayilan kenar uzunlugu: 4.0
- Ekran temizleme servisi kullanilmistir.

## Gereksinimler

- Ubuntu 22.04
- ROS 2 Humble
- Turtlesim

## Calistirma

Workspace klasorune gidin:

```bash
cd ~/ros2_ws
```

Paketi derleyin:

```bash
colcon build --packages-select yildiz_py
```

ROS 2 ortamını tanitin:

```bash
source /opt/ros/humble/setup.bash
source install/setup.bash
```

Birinci terminalde Turtlesim'i baslatin:

```bash
ros2 run turtlesim turtlesim_node
```

Ikinci terminalde yildiz cizme programini calistirin:

```bash
ros2 run yildiz_py yildiz_ciz
```

Kenar uzunlugunu degistirmek icin:

```bash
ros2 run yildiz_py yildiz_ciz --ros-args -p kenar:=3.0
```

## Gelistirici

Mustafa Bahçeci
