<?php
/**
 * robotmaaierkompas.nl — 1.3.19: snelkeuze (compacte modelrijen) en de inklapbare inhoudsopgave "In deze gids".
 *
 * 1. Shortcode [rmk_snelkeuze model="M015,M002"] (in de md: {{snelkeuze model=M015,M002}}).
 *    Per model één compacte rij: modelnaam, functiescore (zoals in de scoretabel), één kenmerk uit de bestaande
 *    kaartgegevens (navigatie en maximale tuingrootte, rmk_card_specs()) en de winkelregels die dat model heeft:
 *    precies dezelfde Bol-, Coolblue- en Amazon-regels als in de productbox (rmk_bol_regel_html() enz.), dus met
 *    rel="sponsored nofollow", de live prijs via rmk.js en de klikmeting (klik.js). Geen analyse, geen plus- en
 *    minpunten. Een model zonder winkelregel krijgt geen knoppenvak. Een onbekend model wordt overgeslagen.
 *    De regel "Advertentie: …" komt één keer per pagina boven de eerste winkelknop (filter in inc/bol.php); staat die
 *    knop in een snelkeuze, dan boven het hele blok, niet per rij.
 * 2. Inhoudsopgave "In deze gids" (nav.rmk-toc met <b id="toc">In deze gids</b>): wordt een <details>. Standaard open;
 *    een klein script direct erachter klapt hem dicht op schermen smaller dan 600 px (vóór het tekenen, geen flits).
 *    Zonder JavaScript blijft hij open, zoals voorheen. Andere inhoudsopgaven ("Op deze pagina", juridisch) ongewijzigd.
 */

defined( 'ABSPATH' ) || exit;

/** Kenmerk voor de rij: "RTK + camera · tot 1.500 m²", alleen uit de kaartgegevens; leeg als beide ontbreken. */
function rmk_snelkeuze_kenmerk( array $m ) {
	$s = array();
	foreach ( rmk_card_specs( $m ) as $c ) {
		$s[ $c[0] ] = $c[2];
	}
	$delen = array();
	if ( null !== ( $s['navigatie'] ?? null ) ) {
		$delen[] = $s['navigatie'];
	}
	if ( null !== ( $s['oppervlak'] ?? null ) ) {
		$delen[] = 'tot ' . $s['oppervlak'];
	}
	return implode( ' · ', $delen );
}

function rmk_snelkeuze_html( $ids ) {
	$ids   = array_values( array_unique( array_filter( array_map( 'trim', explode( ',', (string) $ids ) ) ) ) );
	$rijen = '';
	$functie = false;
	foreach ( $ids as $id ) {
		$m = rmk_get_model( $id );
		if ( ! $m ) {
			continue;
		}
		$knoppen = ( function_exists( 'rmk_bol_regel_html' ) ? rmk_bol_regel_html( $m ) : '' )
			. ( function_exists( 'rmk_coolblue_regel_html' ) ? rmk_coolblue_regel_html( $m ) : '' )
			. ( function_exists( 'rmk_amazon_regel_html' ) ? rmk_amazon_regel_html( $m ) : '' );
		$score   = rmk_model_score( $m );
		$functie = $functie || 'functie' === $score['kind'];
		$kenmerk = rmk_snelkeuze_kenmerk( $m );
		$rijen  .= '<div class="rmk-snelkeuze__rij' . ( $knoppen ? '' : ' rmk-snelkeuze__rij--zonder-knop' ) . '" data-model="' . esc_attr( $m['id'] ) . '">'
			. '<div class="rmk-snelkeuze__info"><p class="rmk-snelkeuze__naam">' . esc_html( $m['naam'] ) . '</p>'
			. ( '' !== $kenmerk ? '<p class="rmk-snelkeuze__kenmerk">' . esc_html( $kenmerk ) . '</p>' : '' )
			. rmk_render_scorecell( $m['scores'] ?? array(), $m['reviews_gelezen'] ?? null, false ) . '</div>'
			. ( $knoppen ? '<div class="rmk-snelkeuze__knoppen">' . $knoppen . '</div>' : '' )
			. '</div>';
	}
	if ( '' === $rijen ) {
		return current_user_can( 'edit_posts' ) ? '<p class="rmk-small">Snelkeuze: geen van de modellen "' . esc_html( implode( ', ', $ids ) ) . '" staat in de modelgegevens.</p>' : '';
	}
	return '<div class="rmk-snelkeuze" data-rmk-snelkeuze>' . $rijen . '</div>'
		. ( $functie ? '<p class="rmk-scorenote rmk-snelkeuze__noot">' . rmk_score_label_html( 'Functiescore: wat deze maaier kan.' ) . '</p>' : '' );
}

add_shortcode( 'rmk_snelkeuze', function ( $atts ) {
	$a = shortcode_atts( array( 'model' => '' ), $atts );
	return rmk_snelkeuze_html( $a['model'] );
} );

/* ------------------------------------------------------------------ inhoudsopgave "In deze gids" */

const RMK_TOC_BREEDTE = 600; // px: smaller dan dit standaard ingeklapt

function rmk_toc_inklapbaar( $html ) {
	if ( false === strpos( (string) $html, 'rmk-toc' ) || false === strpos( (string) $html, 'In deze gids' ) ) {
		return $html;
	}
	return preg_replace_callback(
		'#<nav class="rmk-toc"([^>]*)>\s*<b id="toc"([^>]*)>In deze gids</b>\s*(<ol\b.*?</ol>)\s*</nav>#s',
		function ( $t ) {
			$script = '<script>(function(d){if(d&&window.matchMedia&&window.matchMedia("(max-width: ' . ( RMK_TOC_BREEDTE - 0.02 ) . 'px)").matches){d.open=false;}})(document.currentScript&&document.currentScript.previousElementSibling&&document.currentScript.previousElementSibling.querySelector("details"));</script>';
			return '<nav class="rmk-toc rmk-toc--klap"' . $t[1] . '><details class="rmk-toc__details" open><summary id="toc"' . $t[2] . '>In deze gids</summary>' . $t[3] . '</details></nav>' . $script;
		},
		$html
	);
}
add_filter( 'render_block', function ( $content, $block ) {
	return 'core/html' === ( $block['blockName'] ?? '' ) ? rmk_toc_inklapbaar( $content ) : $content;
}, 20, 2 );
