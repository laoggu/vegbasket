CREATE DATABASE  IF NOT EXISTS `db_vegbasket` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `db_vegbasket`;
-- MySQL dump 10.13  Distrib 8.0.42, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: db_vegbasket
-- ------------------------------------------------------
-- Server version	8.0.42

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
-- Table structure for table `dict_item`
--

DROP TABLE IF EXISTS `dict_item`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `dict_item` (
  `dict_type` varchar(30) NOT NULL,
  `item_code` tinyint NOT NULL,
  `item_name` varchar(50) NOT NULL,
  PRIMARY KEY (`dict_type`,`item_code`),
  KEY `idx_item_code` (`item_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `dim_enterprise`
--

DROP TABLE IF EXISTS `dim_enterprise`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `dim_enterprise` (
  `enterprise_id` bigint NOT NULL AUTO_INCREMENT,
  `unified_code` char(18) NOT NULL,
  `enterprise_name` varchar(100) NOT NULL,
  `nature_cd` tinyint NOT NULL,
  `reg_capital` int DEFAULT NULL,
  `address` varchar(200) DEFAULT NULL,
  `legal_name` varchar(50) DEFAULT NULL,
  `legal_mobile` char(11) DEFAULT NULL,
  `pass_charge_name` varchar(50) DEFAULT NULL,
  `pass_charge_mobile` char(11) DEFAULT NULL,
  `business_scope` text,
  `create_time` datetime DEFAULT CURRENT_TIMESTAMP,
  `update_time` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`enterprise_id`),
  UNIQUE KEY `unified_code` (`unified_code`),
  KEY `fk_e_nature` (`nature_cd`),
  KEY `idx_enterprise_name` (`enterprise_name`),
  FULLTEXT KEY `enterprise_name` (`enterprise_name`,`business_scope`),
  CONSTRAINT `fk_e_nature` FOREIGN KEY (`nature_cd`) REFERENCES `dict_item` (`item_code`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `dim_vehicle`
--

DROP TABLE IF EXISTS `dim_vehicle`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `dim_vehicle` (
  `vehicle_id` bigint NOT NULL AUTO_INCREMENT,
  `enterprise_id` bigint NOT NULL,
  `plate_no` varchar(10) NOT NULL,
  `plate_color` tinyint NOT NULL,
  `vehicle_type` tinyint NOT NULL,
  `emission_gte_v` tinyint DEFAULT '0',
  `rated_load` decimal(5,2) DEFAULT NULL,
  `buy_date` date DEFAULT NULL,
  `create_time` datetime DEFAULT CURRENT_TIMESTAMP,
  `update_time` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`vehicle_id`),
  UNIQUE KEY `plate_no` (`plate_no`),
  KEY `fk_v_ent` (`enterprise_id`),
  KEY `fk_v_color` (`plate_color`),
  KEY `fk_v_type` (`vehicle_type`),
  FULLTEXT KEY `plate_no_2` (`plate_no`),
  CONSTRAINT `fk_v_color` FOREIGN KEY (`plate_color`) REFERENCES `dict_item` (`item_code`),
  CONSTRAINT `fk_v_ent` FOREIGN KEY (`enterprise_id`) REFERENCES `dim_enterprise` (`enterprise_id`),
  CONSTRAINT `fk_v_type` FOREIGN KEY (`vehicle_type`) REFERENCES `dict_item` (`item_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `fact_compliance`
--

DROP TABLE IF EXISTS `fact_compliance`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `fact_compliance` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `report_ym` int NOT NULL,
  `vehicle_id` bigint NOT NULL,
  `illegal_modify` tinyint(1) DEFAULT '0',
  `traffic_violate` smallint DEFAULT '0',
  `accident_cnt` smallint DEFAULT '0',
  PRIMARY KEY (`id`),
  KEY `idx_v_ym` (`vehicle_id`,`report_ym`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `fact_feedback`
--

DROP TABLE IF EXISTS `fact_feedback`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `fact_feedback` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `report_ym` int NOT NULL,
  `enterprise_id` bigint NOT NULL,
  `difficulty` text,
  `suggestion` text,
  PRIMARY KEY (`id`),
  KEY `idx_ent_ym` (`enterprise_id`,`report_ym`),
  FULLTEXT KEY `suggestion` (`suggestion`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `fact_maintain`
--

DROP TABLE IF EXISTS `fact_maintain`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `fact_maintain` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `report_ym` int NOT NULL,
  `enterprise_id` bigint NOT NULL,
  `maintain_cnt` smallint DEFAULT NULL,
  `maintain_amt` decimal(10,2) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_ent_ym` (`enterprise_id`,`report_ym`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `fact_route`
--

DROP TABLE IF EXISTS `fact_route`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `fact_route` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `report_ym` int NOT NULL,
  `vehicle_id` bigint NOT NULL,
  `seq_no` tinyint NOT NULL,
  `road_type` tinyint DEFAULT NULL,
  `arrive_time` datetime DEFAULT NULL,
  `address` varchar(200) DEFAULT NULL,
  `geom` point NOT NULL /*!80003 SRID 4326 */,
  PRIMARY KEY (`id`),
  SPATIAL KEY `sg` (`geom`),
  KEY `idx_v_ym_seq` (`vehicle_id`,`report_ym`,`seq_no`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `fact_transport`
--

DROP TABLE IF EXISTS `fact_transport`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `fact_transport` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `report_ym` int NOT NULL,
  `enterprise_id` bigint NOT NULL,
  `vehicle_id` bigint NOT NULL,
  `product_type` set('1','2','3','4','5','6','7','8','9','10','11','12','13','14','15') DEFAULT NULL,
  `daily_trips` tinyint DEFAULT NULL,
  `monthly_load` decimal(8,2) DEFAULT NULL,
  `monthly_km` int DEFAULT NULL,
  `node_cnt` json DEFAULT NULL,
  PRIMARY KEY (`id`,`report_ym`),
  KEY `idx_ent_ym` (`enterprise_id`,`report_ym`),
  KEY `idx_v_ym` (`vehicle_id`,`report_ym`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
/*!50100 PARTITION BY RANGE (`report_ym`)
(PARTITION p202501 VALUES LESS THAN (202502) ENGINE = InnoDB,
 PARTITION p202502 VALUES LESS THAN (202503) ENGINE = InnoDB,
 PARTITION p202503 VALUES LESS THAN (202504) ENGINE = InnoDB,
 PARTITION p202504 VALUES LESS THAN (202505) ENGINE = InnoDB,
 PARTITION pmax VALUES LESS THAN MAXVALUE ENGINE = InnoDB) */;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `log_revision`
--

DROP TABLE IF EXISTS `log_revision`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `log_revision` (
  `revision_id` bigint NOT NULL AUTO_INCREMENT,
  `table_name` varchar(30) NOT NULL,
  `pk_val` bigint NOT NULL,
  `op_type` enum('I','U','D') DEFAULT NULL,
  `old_row` json DEFAULT NULL,
  `new_row` json DEFAULT NULL,
  `user_id` varchar(50) DEFAULT NULL,
  `ctime` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`revision_id`),
  KEY `idx_tab_pk` (`table_name`,`pk_val`,`ctime`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `survey_enterprise`
--

DROP TABLE IF EXISTS `survey_enterprise`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `survey_enterprise` (
  `survey_id` bigint NOT NULL AUTO_INCREMENT,
  `enterprise_name` varchar(100) DEFAULT NULL,
  `submit_time` datetime DEFAULT NULL,
  `ip` varchar(50) DEFAULT NULL,
  `contact_name` varchar(50) DEFAULT NULL,
  `contact_mobile` char(11) DEFAULT NULL,
  `main_business` text,
  `revenue_2025` bigint DEFAULT NULL,
  `vehicle_plan_3y` int DEFAULT NULL,
  `customer_type` set('1','2','3','4','5','6','7') DEFAULT NULL,
  `difficulty_json` json DEFAULT NULL,
  `suggestion` text,
  `create_time` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`survey_id`),
  KEY `enterprise_name` (`enterprise_name`),
  FULLTEXT KEY `ft_suggestion` (`suggestion`),
  CONSTRAINT `survey_enterprise_ibfk_1` FOREIGN KEY (`enterprise_name`) REFERENCES `dim_enterprise` (`enterprise_name`)
) ENGINE=InnoDB AUTO_INCREMENT=29 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `survey_vehicle`
--

DROP TABLE IF EXISTS `survey_vehicle`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `survey_vehicle` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `survey_id` bigint DEFAULT NULL,
  `plate_no` varchar(10) DEFAULT NULL,
  `vehicle_type` tinyint DEFAULT NULL,
  `plate_color` tinyint DEFAULT NULL,
  `emission_std` varchar(10) DEFAULT NULL,
  `monthly_trips` tinyint DEFAULT NULL,
  `monthly_km` int DEFAULT NULL,
  `monthly_ton` decimal(6,2) DEFAULT NULL,
  `monthly_fee` int DEFAULT NULL,
  `daily_nodes` tinyint DEFAULT NULL,
  `peak_add_trips` tinyint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `survey_id` (`survey_id`),
  KEY `vehicle_type` (`vehicle_type`),
  KEY `plate_color` (`plate_color`),
  CONSTRAINT `survey_vehicle_ibfk_1` FOREIGN KEY (`survey_id`) REFERENCES `survey_enterprise` (`survey_id`),
  CONSTRAINT `survey_vehicle_ibfk_2` FOREIGN KEY (`vehicle_type`) REFERENCES `dict_item` (`item_code`),
  CONSTRAINT `survey_vehicle_ibfk_3` FOREIGN KEY (`plate_color`) REFERENCES `dict_item` (`item_code`)
) ENGINE=InnoDB AUTO_INCREMENT=44 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Temporary view structure for view `vw_enterprise_month`
--

DROP TABLE IF EXISTS `vw_enterprise_month`;
/*!50001 DROP VIEW IF EXISTS `vw_enterprise_month`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `vw_enterprise_month` AS SELECT
 1 AS `enterprise_id`,
 1 AS `enterprise_name`,
 1 AS `report_ym`,
 1 AS `vehicle_cnt`,
 1 AS `total_load_ton`,
 1 AS `total_km`,
 1 AS `violate_cnt`,
 1 AS `accident_cnt`*/;
SET character_set_client = @saved_cs_client;

--
-- Dumping events for database 'db_vegbasket'
--

--
-- Dumping routines for database 'db_vegbasket'
--

--
-- Final view structure for view `vw_enterprise_month`
--

/*!50001 DROP VIEW IF EXISTS `vw_enterprise_month`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`localhost` SQL SECURITY DEFINER */
/*!50001 VIEW `vw_enterprise_month` AS select `e`.`enterprise_id` AS `enterprise_id`,`e`.`enterprise_name` AS `enterprise_name`,`t`.`report_ym` AS `report_ym`,count(distinct `t`.`vehicle_id`) AS `vehicle_cnt`,sum(`t`.`monthly_load`) AS `total_load_ton`,sum(`t`.`monthly_km`) AS `total_km`,sum(`c`.`traffic_violate`) AS `violate_cnt`,sum(`c`.`accident_cnt`) AS `accident_cnt` from ((`dim_enterprise` `e` join `fact_transport` `t` on((`e`.`enterprise_id` = `t`.`enterprise_id`))) left join `fact_compliance` `c` on(((`t`.`vehicle_id` = `c`.`vehicle_id`) and (`t`.`report_ym` = `c`.`report_ym`)))) group by `e`.`enterprise_id`,`t`.`report_ym` */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-12-09 20:23:47
