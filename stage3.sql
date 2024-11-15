/*
 Navicat Premium Dump SQL

 Source Server         : BookLendingsys
 Source Server Type    : MySQL
 Source Server Version : 80036 (8.0.36)
 Source Host           : localhost:3306
 Source Schema         : stage3

 Target Server Type    : MySQL
 Target Server Version : 80036 (8.0.36)
 File Encoding         : 65001

 Date: 13/11/2024 16:58:17
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for book
-- ----------------------------
DROP TABLE IF EXISTS `book`;
CREATE TABLE `book`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `title` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  `description` text CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL,
  `author` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  `published_year` int NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of book
-- ----------------------------

-- ----------------------------
-- Table structure for book_to_type
-- ----------------------------
DROP TABLE IF EXISTS `book_to_type`;
CREATE TABLE `book_to_type`  (
  `book_id` int NOT NULL,
  `type_id` int NOT NULL,
  PRIMARY KEY (`book_id`, `type_id`) USING BTREE,
  INDEX `type_id`(`type_id` ASC) USING BTREE,
  CONSTRAINT `book_to_type_ibfk_1` FOREIGN KEY (`book_id`) REFERENCES `book` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `book_to_type_ibfk_2` FOREIGN KEY (`type_id`) REFERENCES `book_type` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of book_to_type
-- ----------------------------

-- ----------------------------
-- Table structure for book_type
-- ----------------------------
DROP TABLE IF EXISTS `book_type`;
CREATE TABLE `book_type`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `type_name` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of book_type
-- ----------------------------

-- ----------------------------
-- Table structure for borrowing_record
-- ----------------------------
DROP TABLE IF EXISTS `borrowing_record`;
CREATE TABLE `borrowing_record`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `book_id` int NOT NULL,
  `borrowed_at` datetime NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `user_id`(`user_id` ASC) USING BTREE,
  INDEX `book_id`(`book_id` ASC) USING BTREE,
  CONSTRAINT `borrowing_record_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `borrowing_record_ibfk_2` FOREIGN KEY (`book_id`) REFERENCES `book` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of borrowing_record
-- ----------------------------

-- ----------------------------
-- Table structure for cafeteria_menu
-- ----------------------------
DROP TABLE IF EXISTS `cafeteria_menu`;
CREATE TABLE `cafeteria_menu`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `date` date NOT NULL,
  `dishes` text CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  `staff_id` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `staff_id`(`staff_id` ASC) USING BTREE,
  CONSTRAINT `cafeteria_menu_ibfk_1` FOREIGN KEY (`staff_id`) REFERENCES `user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of cafeteria_menu
-- ----------------------------

-- ----------------------------
-- Table structure for event
-- ----------------------------
DROP TABLE IF EXISTS `event`;
CREATE TABLE `event`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `title` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  `location` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  `start_time` datetime NOT NULL,
  `end_time` datetime NOT NULL,
  `description` text CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL,
  `created_by` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `created_by`(`created_by` ASC) USING BTREE,
  CONSTRAINT `event_ibfk_1` FOREIGN KEY (`created_by`) REFERENCES `user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of event
-- ----------------------------

-- ----------------------------
-- Table structure for event_participants
-- ----------------------------
DROP TABLE IF EXISTS `event_participants`;
CREATE TABLE `event_participants`  (
  `event_id` int NOT NULL,
  `participant_id` int NOT NULL,
  PRIMARY KEY (`event_id`, `participant_id`) USING BTREE,
  INDEX `participant_id`(`participant_id` ASC) USING BTREE,
  CONSTRAINT `event_participants_ibfk_1` FOREIGN KEY (`event_id`) REFERENCES `event` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `event_participants_ibfk_2` FOREIGN KEY (`participant_id`) REFERENCES `user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of event_participants
-- ----------------------------

-- ----------------------------
-- Table structure for returning_record
-- ----------------------------
DROP TABLE IF EXISTS `returning_record`;
CREATE TABLE `returning_record`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `book_id` int NOT NULL,
  `returned_at` datetime NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `user_id`(`user_id` ASC) USING BTREE,
  INDEX `book_id`(`book_id` ASC) USING BTREE,
  CONSTRAINT `returning_record_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `returning_record_ibfk_2` FOREIGN KEY (`book_id`) REFERENCES `book` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of returning_record
-- ----------------------------

-- ----------------------------
-- Table structure for student
-- ----------------------------
DROP TABLE IF EXISTS `student`;
CREATE TABLE `student`  (
  `id` int NOT NULL,
  `timetable` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL,
  `dorm` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL,
  `department` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  CONSTRAINT `student_ibfk_1` FOREIGN KEY (`id`) REFERENCES `user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of student
-- ----------------------------
INSERT INTO `student` VALUES (2, '', '', 'null');

-- ----------------------------
-- Table structure for teacher
-- ----------------------------
DROP TABLE IF EXISTS `teacher`;
CREATE TABLE `teacher`  (
  `id` int NOT NULL,
  `office_location` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL,
  `office_hours` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL,
  `modules_taught` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL,
  `department` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  CONSTRAINT `teacher_ibfk_1` FOREIGN KEY (`id`) REFERENCES `user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of teacher
-- ----------------------------
INSERT INTO `teacher` VALUES (4, NULL, NULL, NULL, 'null');
INSERT INTO `teacher` VALUES (6, NULL, NULL, NULL, 'null');

-- ----------------------------
-- Table structure for user
-- ----------------------------
DROP TABLE IF EXISTS `user`;
CREATE TABLE `user`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(150) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  `email` varchar(150) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  `password_hash` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  `role` varchar(50) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  `created_at` datetime NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `email`(`email` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 11 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of user
-- ----------------------------
-- 用代码生成数据库里面的数据
INSERT INTO `user` VALUES (2, 'RuiGuxin', '22@183.com', 'scrypt:32768:8:1$iNon9EUy0buNliEG$6ce047822c9cdaca0a86af06d5b6b2de3e0c6d273ea21ba0a9b036428ecbad65ef59c1888f360719f54295c559e10282ec20837661cd6984dad13554c6a724ea', 'student', '2024-11-13 03:04:10');
INSERT INTO `user` VALUES (3, 'XinRuixin', 'wbudaoa@163.com', 'scrypt:32768:8:1$IFaoOQ9TG7kwnMkT$eebe599d14ca3cfc81ea0bec8cbdc25b13b08d3ef5a58e938a16bb055dff9bd0cc50677bf8682540ac8d8e7c4732c47df53cf9b53efddeb9fdd6fd45df059e98', 'teacher', '2024-11-13 03:04:36');
INSERT INTO `user` VALUES (4, '11111', '12@153.com', 'scrypt:32768:8:1$JPm2rCt4BNbL41LN$fa6e11aea09c3aa4fad5e2a259dfa0a64885a428b61dfe79b19766a5563b74994b66126b8c39d11227671cb6825597627c61135eb099cbf5699ebcb7b61a8c7a', 'teacher', '2024-11-13 04:20:28');
INSERT INTO `user` VALUES (6, 'WangShuahan', 'WangShuahan@163.com', 'scrypt:32768:8:1$H7Qj0CZWoZeLFVKh$d04a0f596a40c8d0796ebf2479252078592da276625d6ef1dfa6eab6f68a2d4dc8825afea3aa2494f9d42780c417bade52347dd44b18d360f376e39c10f7eb5e', 'teacher', '2024-11-13 08:49:33');
INSERT INTO `user` VALUES (7, 'GuDuiXin', 'guduixin@163.com', 'scrypt:32768:8:1$ti6FquIu4h20L8H0$31acdb74a05f86704744e3dff563a24ab6d528504f762d5693b1f9649ed4e9cc251bff6265c7d404389b0cb7eb22b86645da31209a892323038d3f4434ea788b', 'administrator', '2024-11-13 08:49:56');
INSERT INTO `user` VALUES (8, 'WangZiton', 'Wangziton@163.com', 'scrypt:32768:8:1$RPkhn5QzBWEtz3ny$a2fea1eace90cc532fc6117a14d39a820168c13a9db65de4ab3db82a42e8644be4dec6ffa80b0579e4b8462811f944f91a349c4013a9350bcb9e6ff3fff9dc93', 'canteen', '2024-11-13 08:50:15');
INSERT INTO `user` VALUES (9, 'WanZize', 'wanzize@163.com', 'scrypt:32768:8:1$zkrPH5XzcQJzYPaW$b52ba7bc63b289aef42accb08ae40474efc8e02f335dabdaa08a7fbfb243c5260e42acdaa2c0276a637f8972c8f17204ad9fd2b60ff714a869ba4a83b59a4223', 'librarian', '2024-11-13 08:50:50');
INSERT INTO `user` VALUES (10, 'gudiuxin', 'gudiuxin@163.com', 'scrypt:32768:8:1$bISgcGHF5DVPmBDz$0528ac716d7371aae230f7327bf235d629637700581dc38729bbb195b92e19780526f23da4954dadc1965591aafbf5ccf7ae1629e5e114d6b33ee8a93dc768e2', 'administrator', '2024-11-13 08:51:15');

SET FOREIGN_KEY_CHECKS = 1;
