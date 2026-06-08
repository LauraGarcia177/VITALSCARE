-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: info1_pf20261
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `telemetrias`
--

DROP TABLE IF EXISTS `telemetrias`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `telemetrias` (
  `id_registro` int NOT NULL AUTO_INCREMENT,
  `id_medico` int DEFAULT NULL,
  `id_dispositivo` int DEFAULT NULL,
  `id_paciente` varchar(20) DEFAULT NULL,
  `fecha_registro` date DEFAULT NULL,
  `hora_registro` time DEFAULT NULL,
  `bateria` float DEFAULT NULL,
  `impedancia` float DEFAULT NULL,
  `frecuencia_cardiaca` float DEFAULT NULL,
  `hrv` float DEFAULT NULL,
  `actividad_fisica` float DEFAULT NULL,
  `spo2` float DEFAULT NULL,
  `temperatura` float DEFAULT NULL,
  `presion_sistolica` float DEFAULT NULL,
  `presion_diastolica` float DEFAULT NULL,
  PRIMARY KEY (`id_registro`),
  KEY `id_medico` (`id_medico`),
  KEY `id_dispositivo` (`id_dispositivo`),
  CONSTRAINT `telemetrias_ibfk_1` FOREIGN KEY (`id_medico`) REFERENCES `medicos` (`id_medico`),
  CONSTRAINT `telemetrias_ibfk_2` FOREIGN KEY (`id_dispositivo`) REFERENCES `dispositivos` (`id_dispositivo`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `telemetrias`
--

LOCK TABLES `telemetrias` WRITE;
/*!40000 ALTER TABLE `telemetrias` DISABLE KEYS */;
INSERT INTO `telemetrias` VALUES (1,1,1,'CC1001','2026-06-05','12:40:36',85,600,75,45,3,98,36.5,120,80),(2,1,1,'P001','2026-06-01','08:00:00',95,520,72,48,1200,98,36.5,120,80),(3,2,2,'P002','2026-06-01','09:00:00',92,510,78,52,1800,97,36.6,118,79),(4,3,3,'P003','2026-06-01','10:00:00',88,500,70,55,900,99,36.4,115,75),(5,4,4,'P004','2026-06-01','11:00:00',85,530,82,45,3200,96,36.8,122,82),(6,5,5,'P005','2026-06-01','12:00:00',80,495,74,50,1500,98,36.5,119,78),(7,1,1,'P006','2026-06-02','08:00:00',75,520,135,20,1000,95,37.2,145,95),(8,2,2,'P007','2026-06-02','09:00:00',72,510,45,35,600,96,36.5,110,70),(9,3,3,'P008','2026-06-02','10:00:00',15,520,76,48,1200,98,36.6,120,80),(10,4,4,'P009','2026-06-02','11:00:00',80,500,88,40,2000,85,37,130,85),(11,1,1,'1020304050','2026-06-06','14:30:00',85,650,72,55,2.5,98,36.7,120,80);
/*!40000 ALTER TABLE `telemetrias` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-06-08 14:23:52
