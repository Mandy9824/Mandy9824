<?php
/**
 * robotmaaierkompas.nl — klikmeting voor partnerknoppen (1.3.17).
 *
 * - klik.js stuurt bij een klik op een partnerknop (Bol, Coolblue, Amazon; rel="sponsored") met navigator.sendBeacon
 *   een kort bericht naar POST /wp-json/rmk/v1/klik: {"w": winkel, "m": model-id, "p": pad van de pagina}.
 *   De links zelf blijven rechtstreeks naar de winkel, met rel="sponsored nofollow"; de klik wordt niet vertraagd.
 * - Opslag in de bestaande tabel {prefix}rmk_clicks (zie inc/affiliate-redirect.php): tijdstip (UTC), winkel, model,
 *   pad. Geen IP-adres, geen browsergegevens, geen cookie, niets in de lokale opslag van de bezoeker. De user-agent
 *   wordt alleen gelezen om bots over te slaan en niet bewaard.
 * - Alleen geldige berichten: winkel bol/coolblue/amazon, een bestaand model of (1.3.20) een product uit het
 *   mesjesregister bij die winkel (inc/mesjesknop.php; het product-ID komt dan in de kolom model), een pad van een
 *   gepubliceerde pagina.
 *   Maximaal RMK_KLIK_MAX_PER_DAG rijen per dag (bescherming tegen volschrijven van de tabel).
 * - Toegang: inc/techniek.php laat alleen POST /rmk/v1/klik zonder inloggen door (1.3.18); de rest blijft voor beheerders.
 * - Weergave: Extra > Partnerklikken (klikken per pagina en per winkel, laatste 30 dagen) en de beheerroute
 *   GET /wp-json/rmk/v1/klikken (alleen beheerders).
 */

defined( 'ABSPATH' ) || exit;

const RMK_KLIK_WINKELS     = array( 'bol', 'coolblue', 'amazon' );
const RMK_KLIK_MAX_PER_DAG = 5000;
const RMK_KLIK_JS_VER      = '1.3.20'; // 1.3.20: ook mesjesknoppen

/** Controleert een bericht; geeft array( winkel, model, pad ) of null. */
function rmk_klik_valideer( $d ) {
	if ( ! is_array( $d ) ) {
		return null;
	}
	$w = isset( $d['w'] ) && is_string( $d['w'] ) ? strtolower( $d['w'] ) : '';
	$m = isset( $d['m'] ) && is_string( $d['m'] ) ? strtoupper( $d['m'] ) : '';
	$p = isset( $d['p'] ) && is_string( $d['p'] ) ? $d['p'] : '';
	if ( ! in_array( $w, RMK_KLIK_WINKELS, true ) ) {
		return null;
	}
	// Een bestaand model (M###), of (1.3.20) een los product uit het mesjesregister bij precies deze winkel.
	$model   = preg_match( '/^M\d{3}$/', $m ) && rmk_get_model( $m );
	$product = ! $model && preg_match( '/^(?:\d{10,16}|[A-Z0-9]{10})$/', $m ) && function_exists( 'rmk_mesje' ) && rmk_mesje( $w, $m );
	if ( ! $model && ! $product ) {
		return null;
	}
	if ( strlen( $p ) > 255 || ! preg_match( '#^/[a-z0-9/_-]*$#', $p ) || false !== strpos( $p, '//' ) ) {
		return null;
	}
	if ( '/' !== $p && ! rmk_klik_pagina_bestaat( $p ) ) {
		return null;
	}
	return array( $w, $m, $p );
}

function rmk_klik_pagina_bestaat( $pad ) {
	$id = url_to_postid( home_url( $pad ) );
	return $id > 0 && 'publish' === get_post_status( $id );
}

function rmk_klik_opslaan( $winkel, $model, $pad ) {
	global $wpdb;
	rmk_clicks_install();
	$t        = rmk_clicks_table();
	$vandaag  = gmdate( 'Y-m-d 00:00:00' );
	$aantal   = (int) $wpdb->get_var( $wpdb->prepare( "SELECT COUNT(*) FROM $t WHERE tijd >= %s", $vandaag ) ); // phpcs:ignore WordPress.DB.PreparedSQL.InterpolatedNotPrepared
	if ( $aantal >= RMK_KLIK_MAX_PER_DAG ) {
		return false;
	}
	return (bool) $wpdb->insert( $t, array(
		'tijd'   => gmdate( 'Y-m-d H:i:s' ),
		'winkel' => $winkel,
		'model'  => $model,
		'pagina' => $pad,
	), array( '%s', '%s', '%s', '%s' ) );
}

/** Handler van POST /rmk/v1/klik. Antwoordt altijd kort; zegt niets over waarom iets niet geteld is. */
function rmk_klik_route( $request ) {
	$ua = isset( $_SERVER['HTTP_USER_AGENT'] ) ? (string) wp_unslash( $_SERVER['HTTP_USER_AGENT'] ) : '';
	$d  = json_decode( (string) $request->get_body(), true ); // sendBeacon stuurt text/plain
	$ok = false;
	if ( ! rmk_is_bot( $ua ) && ( $v = rmk_klik_valideer( $d ) ) ) {
		$ok = rmk_klik_opslaan( $v[0], $v[1], $v[2] );
	}
	do_action( 'litespeed_control_set_nocache', 'rmk klikmeting' );
	return rest_ensure_response( array( 'ok' => (bool) $ok ) );
}

/** Klikken per pagina en per winkel over de laatste $dagen dagen (UTC). */
function rmk_klik_overzicht( $dagen = 30 ) {
	global $wpdb;
	$t     = rmk_clicks_table();
	$vanaf = gmdate( 'Y-m-d H:i:s', time() - (int) $dagen * DAY_IN_SECONDS );
	$rijen = $wpdb->get_results( $wpdb->prepare( "SELECT pagina, winkel, COUNT(*) AS n FROM $t WHERE tijd >= %s GROUP BY pagina, winkel", $vanaf ), ARRAY_A ); // phpcs:ignore WordPress.DB.PreparedSQL.InterpolatedNotPrepared
	$per   = array();
	$tot   = array_fill_keys( RMK_KLIK_WINKELS, 0 );
	foreach ( (array) $rijen as $r ) {
		$pagina = '' === $r['pagina'] ? '(onbekend)' : $r['pagina'];
		$w      = in_array( $r['winkel'], RMK_KLIK_WINKELS, true ) ? $r['winkel'] : 'overig';
		if ( ! isset( $per[ $pagina ] ) ) {
			$per[ $pagina ] = array_fill_keys( RMK_KLIK_WINKELS, 0 ) + array( 'overig' => 0, 'totaal' => 0 );
		}
		$per[ $pagina ][ $w ]       += (int) $r['n'];
		$per[ $pagina ]['totaal']   += (int) $r['n'];
		$tot[ $w ]                   = ( $tot[ $w ] ?? 0 ) + (int) $r['n'];
	}
	uasort( $per, function ( $a, $b ) { return $b['totaal'] <=> $a['totaal']; } );
	return array( 'dagen' => (int) $dagen, 'vanaf' => $vanaf, 'per_pagina' => $per, 'per_winkel' => $tot, 'totaal' => array_sum( $tot ) );
}

add_action( 'rest_api_init', function () {
	register_rest_route( 'rmk/v1', '/klik', array(
		'methods'             => 'POST',
		'permission_callback' => '__return_true',
		'callback'            => 'rmk_klik_route',
	) );
	register_rest_route( 'rmk/v1', '/klikken', array(
		'methods'             => 'GET',
		'permission_callback' => function () { return current_user_can( 'manage_options' ); },
		'callback'            => function ( $request ) {
			global $wpdb;
			$dagen = max( 1, min( 365, (int) ( $request->get_param( 'dagen' ) ?: 30 ) ) );
			$o     = rmk_klik_overzicht( $dagen );
			$t     = rmk_clicks_table();
			$o['laatste'] = $wpdb->get_results( "SELECT tijd, winkel, model, pagina FROM $t ORDER BY id DESC LIMIT 10", ARRAY_A ); // phpcs:ignore
			return rest_ensure_response( $o );
		},
	) );
} );

/* Script: klein, los van rmk.js (dat blijft ongewijzigd), alleen op de voorkant. */
add_action( 'wp_enqueue_scripts', function () {
	wp_enqueue_script( 'rmk-klik', RMK_URL . '/klik.js', array(), RMK_KLIK_JS_VER, array( 'strategy' => 'defer', 'in_footer' => true ) );
	wp_add_inline_script( 'rmk-klik', 'window.rmkKlik=' . wp_json_encode( array( 'url' => rest_url( 'rmk/v1/klik' ) ) ) . ';', 'before' );
}, 30 );

/* Beheer: Extra > Partnerklikken. */
add_action( 'admin_menu', function () {
	add_management_page( 'Partnerklikken', 'Partnerklikken', 'manage_options', 'rmk-klikken', 'rmk_klik_admin_pagina' );
} );

function rmk_klik_admin_pagina() {
	if ( ! current_user_can( 'manage_options' ) ) {
		return;
	}
	$o      = rmk_klik_overzicht( 30 );
	$namen  = array( 'bol' => 'bol.com', 'coolblue' => 'Coolblue', 'amazon' => 'Amazon' );
	$overig = array_sum( array_column( $o['per_pagina'], 'overig' ) ) > 0;
	echo '<div class="wrap"><h1>Partnerklikken</h1>';
	echo '<p>Klikken op de knoppen naar bol.com, Coolblue en Amazon in de laatste 30 dagen (vanaf ' . esc_html( get_date_from_gmt( $o['vanaf'], 'j-n-Y H:i' ) ) . '). '
		. 'Geteld zonder cookie, IP-adres of browsergegevens; bots tellen niet mee. Een klik is geen verkoop: de winkels rapporteren hun eigen cijfers.</p>';
	echo '<p><strong>Totaal: ' . (int) $o['totaal'] . '</strong>';
	foreach ( $namen as $k => $n ) {
		echo ' · ' . esc_html( $n ) . ': ' . (int) ( $o['per_winkel'][ $k ] ?? 0 );
	}
	echo '</p>';
	if ( ! $o['per_pagina'] ) {
		echo '<p>Nog geen klikken in deze periode.</p></div>';
		return;
	}
	echo '<table class="widefat striped" style="max-width:60rem"><thead><tr><th>Pagina</th>';
	foreach ( $namen as $n ) {
		echo '<th style="text-align:right">' . esc_html( $n ) . '</th>';
	}
	echo ( $overig ? '<th style="text-align:right">Overig</th>' : '' ) . '<th style="text-align:right">Totaal</th></tr></thead><tbody>';
	foreach ( $o['per_pagina'] as $pad => $r ) {
		echo '<tr><td><a href="' . esc_url( home_url( $pad ) ) . '">' . esc_html( $pad ) . '</a></td>';
		foreach ( array_keys( $namen ) as $k ) {
			echo '<td style="text-align:right">' . (int) $r[ $k ] . '</td>';
		}
		echo ( $overig ? '<td style="text-align:right">' . (int) $r['overig'] . '</td>' : '' ) . '<td style="text-align:right"><strong>' . (int) $r['totaal'] . '</strong></td></tr>';
	}
	echo '</tbody></table></div>';
}
