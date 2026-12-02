<?php
/**
 * robotmaaierkompas.nl — 1.3.20: winkelknop voor een los product (mesjes).
 *
 * Shortcode [rmk_mesjesknop winkel="bol|amazon" id="…"] (in de md: {{mesjesknop winkel=bol id=…}}).
 * - Eén knop "Bekijk bij bol.com" of "Bekijk bij Amazon", rel="sponsored nofollow", zonder prijs en zonder afbeelding.
 * - Bol: dezelfde partnerlink als de modelknoppen (rmk_bol_link(): site-ID, f=api, subid = paginanaam). De productpagina
 *   staat in het register hieronder (uit het blad Mesjes van robotmaaierkompas_modeldata_v3/v4.xlsx, 2-12-2026).
 * - Amazon: https://www.amazon.nl/dp/<ASIN>?tag=<RMK_AMAZON_TAG> (rmk_amazon_link()).
 * - Alleen met de bestaande schakelaars: Bol met rmk_bol_zichtbaar(), Amazon met rmk_amazon_zichtbaar(); anders geen knop.
 *   Alleen producten uit het register; een onbekend product geeft geen knop (beheerders zien een melding).
 * - De regel "Advertentie: …" komt één keer per blok (tabel of alinea met mesjesknoppen), zie rmk_mesjes_advertentie().
 * - Klikmeting: klik.js stuurt winkel en product-ID (data-rmk-mesje="winkel:id"); inc/klikmeting.php telt alleen
 *   producten uit dit register (rmk_mesje()).
 */

defined( 'ABSPATH' ) || exit;

/** Register: winkel => id => naam (Bol: ook de productpagina). Alleen originele sets uit het blad Mesjes. */
function rmk_mesjes_register() {
	return apply_filters( 'rmk_mesjes_register', array(
		'bol'    => array(
			'9300000129723346' => array( 'naam' => 'Husqvarna Automower Classic Messen 9 Stuks', 'url' => 'https://www.bol.com/nl/nl/p/husqvarna-robotmaaier-mesjes-carbon-steel-9-stuks/9300000129723346/' ),
			'9300000030166017' => array( 'naam' => 'Husqvarna Automower Endurance Messen 6 Stuks', 'url' => 'https://www.bol.com/nl/nl/p/husqvarna-endurance-mesjes-robotmaaier/9300000030166017/' ),
			'9300000284868542' => array( 'naam' => 'Roborock Reservemessen Robotmaaier 12 Stuks', 'url' => 'https://www.bol.com/nl/nl/p/roborock-reservemessen-robotmaaier-12-stuks-originele-vervangende-mesjes-voor-q-s-en-z-serie-robotmaaiers/9300000284868542/' ),
		),
		'amazon' => array(
			'B0C8G2THPV' => array( 'naam' => 'Husqvarna Automower Endurance Messen' ),
			'B0BVBY8TXY' => array( 'naam' => 'Husqvarna Automower Endurance Messen 45-delig' ),
			'B06WP6YRKS' => array( 'naam' => 'WORX WA0190 Landroid vervangingsmessen' ),
			'B0DW9FV7HV' => array( 'naam' => 'Vervangingsmessenset voor MOVA-robotmaaiers' ),
			'B0HCNML85S' => array( 'naam' => 'Segway Vervangende messen plus 12 stuks' ),
			'B0DTY9CBKN' => array( 'naam' => 'eufy Vervangingsmesjes Robotmaaier 3x 9 Stuks' ),
		),
	) );
}

/** Product uit het register, of null. Winkel klein, id zoals in het register (Bol cijfers, Amazon ASIN in hoofdletters). */
function rmk_mesje( $winkel, $id ) {
	$winkel = strtolower( trim( (string) $winkel ) );
	$id     = strtoupper( trim( (string) $id ) );
	$r      = rmk_mesjes_register();
	return isset( $r[ $winkel ][ $id ] ) ? $r[ $winkel ][ $id ] : null;
}

function rmk_mesjesknop_html( $winkel, $id ) {
	$winkel = strtolower( trim( (string) $winkel ) );
	$id     = strtoupper( trim( (string) $id ) );
	$p      = rmk_mesje( $winkel, $id );
	if ( ! $p ) {
		return current_user_can( 'edit_posts' ) ? '<span class="rmk-small">Mesjesknop: "' . esc_html( $winkel . ' ' . $id ) . '" staat niet in het register.</span>' : '';
	}
	if ( 'bol' === $winkel ) {
		if ( ! function_exists( 'rmk_bol_zichtbaar' ) || ! rmk_bol_zichtbaar() ) {
			return '';
		}
		$href  = esc_url( rmk_bol_link( $p['url'], $p['naam'], null ) );
		$tekst = 'Bekijk bij bol.com';
	} else {
		if ( ! function_exists( 'rmk_amazon_zichtbaar' ) || ! rmk_amazon_zichtbaar() ) {
			return '';
		}
		$href  = esc_attr( rmk_amazon_link( $id, rmk_amazon_tag() ) ); // ASIN en tag zijn gecontroleerd, zoals in inc/amazon.php
		$tekst = 'Bekijk bij Amazon';
	}
	return '<span class="rmk-mesjesknop" data-rmk-mesje="' . esc_attr( $winkel . ':' . $id ) . '"><a class="rmk-btn rmk-btn--primary" href="' . $href . '" rel="sponsored nofollow">' . $tekst . '</a></span>';
}

add_shortcode( 'rmk_mesjesknop', function ( $atts ) {
	$a = shortcode_atts( array( 'winkel' => '', 'id' => '' ), $atts );
	return rmk_mesjesknop_html( $a['winkel'], $a['id'] );
} );

/**
 * Advertentieregel één keer per blok met mesjesknoppen: vóór elke tabel (div.rmk-tablewrap) of alinea met een
 * mesjesknop, tenzij direct boven dat blok al een advertentieregel staat. Na de algemene regel in inc/bol.php (25),
 * die alleen naar model-knoppen kijkt (data-rmk-bol, data-rmk-cb, data-rmk-amazon).
 */
function rmk_mesjes_advertentie_plaats( $html ) {
	$uit = preg_replace_callback(
		'#<div class="rmk-tablewrap"><table\b.*?</table></div>|<p\b[^>]*>(?:(?!</p>).)*?data-rmk-mesje.*?</p>#s',
		function ( $b ) {
			return false === strpos( $b[0], 'data-rmk-mesje' ) ? $b[0] : "\x00RMKAFF\x00" . $b[0];
		},
		$html
	);
	if ( null === $uit ) {
		return $html;
	}
	$delen = explode( "\x00RMKAFF\x00", $uit );
	$html  = array_shift( $delen );
	foreach ( $delen as $deel ) {
		$al    = (bool) preg_match( '#<p class="rmk-affnote">(?:(?!</p>).)*</p>\s*$#s', $html );
		$html .= ( $al ? '' : rmk_bol_advertentie_html() ) . $deel;
	}
	return $html;
}
add_filter( 'the_content', 'rmk_mesjes_advertentie_plaats', 26 );
