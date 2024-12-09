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

 Date: 09/12/2024 20:59:59
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for alembic_version
-- ----------------------------
DROP TABLE IF EXISTS `alembic_version`;
CREATE TABLE `alembic_version`  (
  `version_num` varchar(32) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  PRIMARY KEY (`version_num`) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of alembic_version
-- ----------------------------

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
  `is_borrowed` tinyint(1) NOT NULL DEFAULT 0,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of book
-- ----------------------------
INSERT INTO `book` VALUES (1, '32232332', '124142123', '233', 2323, 0);
INSERT INTO `book` VALUES (2, '2324', '3434', '3434', 4343434, 0);

-- ----------------------------
-- Table structure for book_to_type
-- ----------------------------
DROP TABLE IF EXISTS `book_to_type`;
CREATE TABLE `book_to_type`  (
  `book_id` int NOT NULL,
  `type_id` int NOT NULL,
  UNIQUE INDEX `book_to_type_uc`(`book_id` ASC, `type_id` ASC) USING BTREE,
  INDEX `type_id`(`type_id` ASC) USING BTREE,
  CONSTRAINT `book_to_type_ibfk_1` FOREIGN KEY (`book_id`) REFERENCES `book` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT,
  CONSTRAINT `book_to_type_ibfk_2` FOREIGN KEY (`type_id`) REFERENCES `book_type` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of book_to_type
-- ----------------------------
INSERT INTO `book_to_type` VALUES (1, 3);

-- ----------------------------
-- Table structure for book_type
-- ----------------------------
DROP TABLE IF EXISTS `book_type`;
CREATE TABLE `book_type`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `type_name` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 6 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of book_type
-- ----------------------------
INSERT INTO `book_type` VALUES (1, '1233332231');
INSERT INTO `book_type` VALUES (2, 'ar22t');
INSERT INTO `book_type` VALUES (3, '1233231');
INSERT INTO `book_type` VALUES (4, 'art');
INSERT INTO `book_type` VALUES (5, 'dont');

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
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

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
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of cafeteria_menu
-- ----------------------------

-- ----------------------------
-- Table structure for event
-- ----------------------------
DROP TABLE IF EXISTS `event`;
CREATE TABLE `event`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `title` varchar(255) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  `location` varchar(255) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL,
  `start_time` datetime NULL DEFAULT NULL,
  `end_time` datetime NULL DEFAULT NULL,
  `description` text CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL,
  `created_by` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `event_ibfk_1`(`created_by` ASC) USING BTREE,
  CONSTRAINT `event_ibfk_1` FOREIGN KEY (`created_by`) REFERENCES `user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 4 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = Dynamic;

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
  INDEX `event_participants_ibfk_2`(`participant_id` ASC) USING BTREE,
  CONSTRAINT `event_participants_ibfk_1` FOREIGN KEY (`event_id`) REFERENCES `event` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `event_participants_ibfk_2` FOREIGN KEY (`participant_id`) REFERENCES `user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of event_participants
-- ----------------------------
CREATE TABLE `event_registration` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `user_id` INT NOT NULL,
  `event_id` INT NOT NULL,
  PRIMARY KEY (`id`),
  CONSTRAINT `event_registration_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `user` (`id`) ON DELETE CASCADE,
  CONSTRAINT `event_registration_ibfk_2` FOREIGN KEY (`event_id`) REFERENCES `event` (`id`) ON DELETE CASCADE
);

-- ----------------------------
-- Table structure for exampaper
-- ----------------------------
DROP TABLE IF EXISTS `exampaper`;
CREATE TABLE `exampaper`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `title` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  `year` int NOT NULL,
  `pdf_path` varchar(255) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 13 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of exampaper
-- ----------------------------
INSERT INTO `exampaper` VALUES (10, 'ACK spoofing', 2004, 'static\\pdf\\Software_Methodology_-_Project_1.pdf');
INSERT INTO `exampaper` VALUES (11, 'COMPEE', 2016, 'static\\pdf\\Grading_Criteria_for_Project_Milestone-1.pdf');
INSERT INTO `exampaper` VALUES (12, 'COMP66', 2022, 'static\\pdf\\COMP3008J___Tutorial_2-6.pdf');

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
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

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
  CONSTRAINT `student_ibfk_1` FOREIGN KEY (`id`) REFERENCES `user` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of student
-- ----------------------------
INSERT INTO `student` VALUES (11, '', '', 'null');
INSERT INTO `student` VALUES (25, '', '', 'null');
INSERT INTO `student` VALUES (26, '', '', 'null');
INSERT INTO `student` VALUES (28, '', '', 'null');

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
  CONSTRAINT `teacher_ibfk_1` FOREIGN KEY (`id`) REFERENCES `user` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of teacher
-- ----------------------------
INSERT INTO `teacher` VALUES (6, NULL, NULL, NULL, 'null');
INSERT INTO `teacher` VALUES (12, NULL, NULL, NULL, 'null');
INSERT INTO `teacher` VALUES (17, NULL, NULL, NULL, 'null');
INSERT INTO `teacher` VALUES (18, NULL, NULL, NULL, 'null');
INSERT INTO `teacher` VALUES (22, NULL, NULL, NULL, 'null');
INSERT INTO `teacher` VALUES (23, NULL, NULL, NULL, 'null');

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
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `email`(`email` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 29 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of user
-- ----------------------------
INSERT INTO `user` VALUES (3, 'XinRuixin', 'wbudaoa@163.com', 'scrypt:32768:8:1$IFaoOQ9TG7kwnMkT$eebe599d14ca3cfc81ea0bec8cbdc25b13b08d3ef5a58e938a16bb055dff9bd0cc50677bf8682540ac8d8e7c4732c47df53cf9b53efddeb9fdd6fd45df059e98', 'teacher', '2024-11-13 03:04:36');
INSERT INTO `user` VALUES (6, 'WangShuahan', 'WangShuahan@163.com', 'scrypt:32768:8:1$H7Qj0CZWoZeLFVKh$d04a0f596a40c8d0796ebf2479252078592da276625d6ef1dfa6eab6f68a2d4dc8825afea3aa2494f9d42780c417bade52347dd44b18d360f376e39c10f7eb5e', 'teacher', '2024-11-13 08:49:33');
INSERT INTO `user` VALUES (10, 'gudiuxin', 'gudiuxin@163.com', 'scrypt:32768:8:1$bISgcGHF5DVPmBDz$0528ac716d7371aae230f7327bf235d629637700581dc38729bbb195b92e19780526f23da4954dadc1965591aafbf5ccf7ae1629e5e114d6b33ee8a93dc768e2', 'administrator', '2024-11-13 08:51:15');
INSERT INTO `user` VALUES (11, 'ruixin', 'ruixin@163.com', 'scrypt:32768:8:1$3YlXwmt6zUnIlkG8$3efbc6ec35ea4306db6a0c455a6abed4be39a7c1bdc49955422c72640f118033d562eac730a8ae7535b3be16350a36458e2383740cb80caa3bf58f469647ac5b', 'student', '2024-11-18 14:36:22');
INSERT INTO `user` VALUES (12, 'shuhan', 'shuhan@163.com', 'scrypt:32768:8:1$T3d6xtG6Cf6jWQ01$336e651fadb85f30910a9da97110a471c08162d9cd39795674b8ac6810a4c3249c19b65caa48d63dfab62f5316d7d6938041a4e2efb3f21e9f592b4011698752', 'teacher', '2024-11-18 14:37:09');
INSERT INTO `user` VALUES (13, 'zitong', 'zitong@163.com', 'scrypt:32768:8:1$V1wq2yMjSynkhsWX$821adf3d02c650cfd01f3bf7dc6b6126e9cefade64e5ace93e31aba5e3102fa4d7b72a21d2e01eec2bbb7c62b539fe929e0ea5f542b5264b11110093d92ec738', 'librarian', '2024-11-18 14:42:39');
INSERT INTO `user` VALUES (14, 'ruixinxin', 'ruixinxin@163.com', 'scrypt:32768:8:1$MuuAThGnzF2kaxrr$a14e31f1a1deaa3d59443638e778938341aa18611e6d509075eb6a41e0fb6cbf23362b60d60942b4387c50fee8b800fe05ae67f27896ece2f3ae53a17bbea25f', 'administrator', '2024-11-18 14:44:56');
INSERT INTO `user` VALUES (15, '12222', '1231@123.com', 'scrypt:32768:8:1$J0dMC1pQdoGtjwVM$a30f03ded374472e6353f3ad63ef273075a0d0f00b98eaf29e87b7be1d362b7dfe1b52e5edbdf3e202c72b8d5ebb731512059c4cae25f92d32a6e4849d289d55', 'canteen', '2024-11-18 14:46:34');
INSERT INTO `user` VALUES (16, 'ruiruir', 'ruirui@163.com', 'scrypt:32768:8:1$VGRmA3lceE03NV9E$552e89dce398b57ed22a7b5e70c42942adc602ed88346d9602b59546ce05eb0157c97c59d639f74901ed715d9e64d7fede9e6e217c06a6f5cfc839682d3bc9dd', 'librarian', '2024-11-18 14:47:38');
INSERT INTO `user` VALUES (17, '123333', '123333@163.com', 'scrypt:32768:8:1$irZWk5tHkODseWmq$6fc8a3a5ca9330aaad3c8775613a253af6da02b47ee854b2a93500cbdd5f7d1a4dec2486ce181a7f9d689845f3f36b6a300d024298f5f98a6156faa1fb88e3e0', 'teacher', '2024-11-18 14:48:41');
INSERT INTO `user` VALUES (18, '22222', '22222@163.com', 'scrypt:32768:8:1$xFowcWROAEAFsbY5$5ee95b7dc4a796d6df25096f3cbe07b8da6d81462da59814ee7d93ad607efe6cf7953a6e1ccfec68b409b461fbfa6452aa0c7b143d0c5b2c7a8e05303f5de02e', 'teacher', '2024-11-18 15:17:07');
INSERT INTO `user` VALUES (19, 'zitongwan', 'zitongwan@163.com', 'scrypt:32768:8:1$lE92STgEonaP1Tty$28f29fe3824ca7b54d3f4d08e6411c3401b4122bdd37e4152aa62f36822d1f801027809e2bbe0e6e57c5ffe1baae46bda47e22cfffb4213dd9f842fa4e4e0ff8', 'canteen', '2024-11-18 15:21:29');
INSERT INTO `user` VALUES (20, 'wangzitong', 'wangzitong@163.com', 'scrypt:32768:8:1$yngbf90GBgU2inOc$eb8deed172426bd64e14209f48d3e14716807b78a7320aa16c26cf62d6c75d3802d0d07c3e2d969f804d804145f59ced3bf57d41180e026b906689dcbc339701', 'canteen', '2024-11-18 15:23:12');
INSERT INTO `user` VALUES (21, 'guruxin', 'guruxin@163.com', 'scrypt:32768:8:1$49H83EHZOl3jFT9L$cc30e059c793c1fa1887b8d4ec8a21128a85c9192ad7954e4b303bad02a84d50323135794180e49a9d04622bf8c7e6f418d9fec9f3fc409cdbdc628892964862', 'librarian', '2024-11-18 15:24:32');
INSERT INTO `user` VALUES (22, 'qinshihuang', 'qinshihuang@163.com', 'scrypt:32768:8:1$YkX6IbHxoFkvymdb$dabc9ab67504fb50d8972d8dfb8510b7d097c50b4c6252eaaa39ca3661e3bf263e884565e9e1b029591c9795d6c933b9e2e357c14e8344f7eb8220dadc3a7579', 'teacher', '2024-11-18 15:28:25');
INSERT INTO `user` VALUES (23, 'yingzheng', 'yingzheng@163.com', 'scrypt:32768:8:1$3XitUptyiPWwEMD3$11fb3e52a8a8ecfc9cf5601e4952d68a6da57455c3ead9fbb722012941432cadac599c79c3da197b601f8730d33a041b1dafe8634dd28dad43186382c161a2bf', 'teacher', '2024-11-18 15:31:03');
INSERT INTO `user` VALUES (24, '4444@163.com', '4444@163.com', 'scrypt:32768:8:1$bWMVqOICgsmiZMMK$abdb19517df260593fde38e2eaadc54a0e475d9b13214be6b6c6105d181b993626dcfd57aae1014dd9cc12ceb47b1e72d65da0731d9d3a381a5154fd96a193a2', 'librarian', '2024-12-04 08:08:46');
INSERT INTO `user` VALUES (25, 'a111', '777@gmail.com', 'scrypt:32768:8:1$BausPbENmxE9ImNI$d8fdf89ea94d2ac1b8cba5c6feac782d2914b20aecf04e9277530ba57548aea1726ed591fff4af86eabdc951390ff0a67848e2f91c94838b0a1dc2ea6d699465', 'student', '2024-12-05 05:35:38');
INSERT INTO `user` VALUES (26, '4444', '666@163.com', 'scrypt:32768:8:1$j7o6H0jloJ9OLBg7$383d095941e7cc7a70f1573db9f928807edc2fd6331d623a4b68f602d2126aed2bc5c2e237e65634989e7cc3e97ee44230f365d45e31c192319fe39809afb88e', 'student', '2024-12-05 05:36:00');
INSERT INTO `user` VALUES (27, '234@163.com', '234@163.com', 'scrypt:32768:8:1$2nZi1qyV8tPkKs3y$2184e764f80cfbcf6897d73c13f8d3860f16ace029b7f5758bb60b7f7bbf653f0ff1ac361770792866b2748704189f2178ef02eaf16ad4f9b35c8101ae41a465', 'librarian', '2024-12-07 06:58:08');
INSERT INTO `user` VALUES (28, '444234@163.com', '444234@163.com', 'scrypt:32768:8:1$HQo8cOc6RXvV6Pox$9cb7d4bc61b4051c2eb65e9c0ae122ef9fec268ec65fbe01b600e7846ceaf2cfb07497eca5395236857c67eedd469c4be8a369f4d6b14e7d625829fa6c498937', 'student', '2024-12-09 12:43:12');

SET FOREIGN_KEY_CHECKS = 1;
