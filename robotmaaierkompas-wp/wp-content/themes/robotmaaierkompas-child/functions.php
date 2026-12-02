<?php
/**
 * Robotmaaierkompas child theme.
 */
defined( 'ABSPATH' ) || exit;

require_once get_stylesheet_directory() . '/robotmaaierkompas/robotmaaierkompas-setup.php';
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/data.php';
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/score.php';
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/bol.php';
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/bol-bewaking.php';
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/coolblue.php';
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/amazon.php';
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/prijzen.php';
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/affiliate-redirect.php';
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/klikmeting.php'; // 1.3.17
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/snelkeuze.php'; // 1.3.19
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/mesjesknop.php'; // 1.3.20
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/techniek.php';
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/bouw.php';
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/auteur.php';
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/beeld.php';
require_once get_stylesheet_directory() . '/robotmaaierkompas/inc/redactie.php';

/* Geen stijlen van het hoofdthema laden die we niet gebruiken (fonts van Twenty Twenty-Five). */
add_action( 'wp_enqueue_scripts', function () {
	wp_dequeue_style( 'twentytwentyfive-style' );
}, 20 );
