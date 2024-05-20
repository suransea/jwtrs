//! Base64 Wrapper

use base64ct::{Base64UrlUnpadded, Encoding};

/// Encodes the specific bytes to a base64 string.
#[inline]
pub fn from_bytes(bytes: impl AsRef<[u8]>) -> String {
    Base64UrlUnpadded::encode_string(bytes.as_ref())
}

/// Decodes the base64 string to bytes as `Vec<u8>`.
#[inline]
pub fn to_bytes(s: &str) -> Result<Vec<u8>, base64ct::Error> {
    Base64UrlUnpadded::decode_vec(s)
}
