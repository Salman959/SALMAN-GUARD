package com.example.data

import kotlinx.coroutines.flow.Flow

class KeywordRepository(private val keywordDao: KeywordDao) {
    val allKeywords: Flow<List<Keyword>> = keywordDao.getAllKeywords()

    suspend fun insert(keyword: Keyword) {
        keywordDao.insertKeyword(keyword)
    }

    suspend fun insertAll(keywords: List<Keyword>) {
        keywordDao.insertKeywords(keywords)
    }

    suspend fun delete(word: String) {
        keywordDao.deleteKeyword(word)
    }

    suspend fun deleteAll() {
        keywordDao.deleteAllKeywords()
    }
}
